"""One-shot music handover for the NYE lock. Never moves a laser cue.

Only a real, explicitly armed night or an audio rehearsal starts this task.
Apple events run off the BLE loop. All deadlines use the runner's ShowClock.
"""

from __future__ import annotations

import asyncio
import re
import statistics
import subprocess
import time

from lightelf.spotify import SpotifyApp
from shows import audio, eagle_rock as song

FADE = 5.0
CHECK_LEAD = 12.0
MAX_ERROR = .09
RETURN_DELAY = 10.0
FADE_IN = 3.0
RETRY = 1.0              # between tries to quieten Spotify, and between checks on the MP3
SAVED_VOLUME_AGE = 600.0  # a volume saved longer ago than this belongs to another run
FIREFLY_ID = "2s9C5THb9llwyVXtjveV4E"  # Firefly, Mura Masa and Nao, 3:48
PLAYLIST = audio.ROOT / "music" / "playlist" / "after-eagle-rock.txt"


def playlist_pool(path=PLAYLIST):
    """Private snapshot. The first line is the context, then one Spotify track ID per line."""
    ids = path.read_text().split()
    if len(ids) < 2 or any(not re.fullmatch(r"[a-zA-Z0-9]{22}", item) for item in ids):
        raise ValueError("Expected a Spotify playlist ID and track IDs")
    return ids[0], tuple(dict.fromkeys(ids[1:]))


def firefly_context(path=PLAYLIST):
    """Keep the playlist ID private and verify the exact recording before the show."""
    context, tracks = playlist_pool(path)
    if FIREFLY_ID not in tracks:
        raise ValueError("Firefly by Mura Masa and Nao is missing from the playlist snapshot")
    return context


class Desktop:
    """Bounded Spotify control. Commands only receive a fixed URI or numeric values."""

    def __init__(self, clock):
        self.app = SpotifyApp(now=clock.now)
        self.app.allowed = True  # never wait for a permission dialog in the lock

    async def read(self):
        state = await asyncio.to_thread(self.app.read)
        if state.status.startswith("error") or state.status == "not running":
            raise RuntimeError(state.status)
        return state

    async def command(self, action):
        script = ('if application "Spotify" is not running then error "Spotify closed"\n'
                  'tell application "Spotify"\n' + action + '\nend tell')
        result = await asyncio.to_thread(subprocess.run, ["osascript", "-e", script],
                                         timeout=2, capture_output=True, text=True, check=True)
        return result.stdout.strip()

    async def volume(self):
        level = int(await self.command("return sound volume"))
        if not 0 <= level <= 100:
            raise RuntimeError("Spotify volume unavailable")
        return level

    async def set_volume(self, value):
        await self.command(f"set sound volume to {value}")

    async def launch(self):
        await self.command(f'play track "{song.URI}"')

    async def seek(self, position):
        await self.command(f'if (id of current track) is "{song.URI}" then set player position to {position:.3f}')


def load_local():
    """Use the AVFoundation device clock. PyObjC's core and Foundation ship with the Mac BLE setup."""
    import Foundation
    import objc
    Foundation.NSBundle.bundleWithPath_("/System/Library/Frameworks/AVFoundation.framework").load()
    url = Foundation.NSURL.fileURLWithPath_(str(song.AUDIO))
    player = objc.lookUpClass("AVAudioPlayer").alloc().initWithContentsOfURL_error_(url, None)
    if player is None or abs(player.duration() - song.DURATION) > .15:
        raise RuntimeError(f"Missing or wrong Eagle Rock recording at {song.AUDIO}")
    return player


async def _pause(clock, desktop, log):
    """Spotify may acknowledge pause before its player state catches up."""
    await desktop.command("pause")
    began = clock.now()
    first = await desktop.read()
    state = first
    retried = False
    while state.playing:
        elapsed = clock.now() - began
        if state.track_id != first.track_id:
            raise RuntimeError("Spotify selection changed while waiting for pause")
        if elapsed >= 4:
            raise RuntimeError(f"Spotify did not pause after {elapsed:.1f}s")
        if elapsed >= 1 and not retried:
            log("NYE      Spotify still playing. Retrying pause once.")
            await desktop.command("pause")
            retried = True
        await clock.sleep(.15)
        state = await desktop.read()
    if state.status not in ("paused", "stopped"):
        raise RuntimeError(f"Spotify pause unconfirmed ({state.status})")
    return state


async def _cue_spotify(clock, desktop, start, log):
    """Audition muted so an unsupported local URI can fall back before the first sample."""
    await desktop.launch()
    for _ in range(5):
        await clock.sleep(.10)
        state = await desktop.read()
        if song.matches(state) and state.playing:
            await _pause(clock, desktop, log)
            await desktop.seek(0)
            held = await desktop.read()
            if song.matches(held) and not held.playing:
                return
            break
        if clock.now() > start - .55:
            break
    raise RuntimeError("Spotify did not cue the Eagle Rock URI")


def _local(clock, player, start, log):
    when = max(start, clock.now() + .20)
    player.setCurrentTime_(when - start)
    if not player.playAtTime_(player.deviceCurrentTime() + when - clock.now()):
        raise RuntimeError("Mac could not schedule the MP3")
    log(f"NYE      local MP3 scheduled from {when - start:.3f}s")


class _Recording:
    """Keeps the MP3 going. A pulled cable or a changed output can stop it, or refuse to start it."""

    def __init__(self, clock, player, start, log):
        self.clock, self.player, self.start, self.log = clock, player, start, log
        self.check_from = start + .5
        self.failures = 0
        self.reported = False

    def keep(self):
        """Rejoin at the elapsed position if it has stopped, so the kick stays on midnight."""
        now = self.clock.now()
        if now < self.check_from or now >= self.start + song.DURATION - 1:
            return
        if self.player.isPlaying():
            self.failures = 0
            if not self.reported and now >= self.start + 1.5:
                self.reported = True
                self.log(f"NYE      MP3 position error {self.player.currentTime() - (now - self.start):+.3f}s")
            return
        self.check_from = now + RETRY
        try:
            _local(self.clock, self.player, self.start, self.log if not self.failures else _no_log)
        except Exception as error:
            reason = str(error)
        else:
            reason = "rejoining on the clock"
        self.failures += 1
        if self.failures == 1 or self.failures % 10 == 0:
            self.log(f"WARNING: MP3 is not playing ({reason}). Check the audio output.")


def _no_log(_message):
    pass


def _saved_volume(path):
    """The volume a run that was killed mid-fade had set out to restore, if that was moments ago."""
    try:
        if path is None or time.time() - path.stat().st_mtime > SAVED_VOLUME_AGE:
            return None
        level = int(path.read_text())
    except (OSError, ValueError):
        return None
    return level if 0 < level <= 100 else None


def _save_volume(path, level):
    """level None: it has been put back, so forget it. Never a reason to fail the handover."""
    if path is None:
        return
    try:
        if level:
            path.write_text(str(level))
        elif level is None:
            path.unlink(missing_ok=True)
    except OSError:
        pass


async def _return_music(clock, desktop, original, held, context, log):
    """Recheck for a DJ takeover after the quiet interval, before touching Spotify."""
    state = await desktop.read()
    if held is not None:
        if state.playing or state.track_id != held.track_id:
            log("NYE      Spotify changed during Eagle Rock. Leaving the new selection alone.")
            return
    elif state.playing or (not song.matches(state) and state.status != "stopped"):
        log("NYE      Spotify already moved on. Leaving the new selection alone.")
        return
    resume = original.playing and state.track_id == original.track_id and not song.matches(state)
    if not context and not resume:
        return
    level = await desktop.volume()
    try:
        await desktop.set_volume(0)
        if context:
            await desktop.command(f'play track "spotify:track:{FIREFLY_ID}" in context "spotify:playlist:{context}"')
            for _ in range(8):
                await clock.sleep(.12)
                playing = await desktop.read()
                if playing.playing and playing.track_id == FIREFLY_ID:
                    log(f"NYE      playlist playing Firefly at T{clock.now():+.3f}s")
                    break
            else:
                log("WARNING: Spotify did not confirm Firefly. Check playback.")
                return
        else:
            await desktop.command("play")
            log("NYE      resumed Spotify after Eagle Rock")
        begin = clock.now()
        for step in range(1, 20):
            await clock.sleep_until(begin + FADE_IN * step / 20)
            await desktop.set_volume(round(level * step / 20))
        await clock.sleep_until(begin + FADE_IN)
    finally:
        await desktop.set_volume(level)


async def _check(clock, desktop, start, log):
    """Correct a slow start before the count. Take three samples to reject stale reads."""
    for deadline in (start + 2, start + 6, -20, -14):
        await clock.sleep_until(deadline)
        if clock.now() >= -11:
            return
        errors = []
        for _ in range(3):
            state = await desktop.read()
            if not (state.playing and song.matches(state)):
                log("NYE      Spotify changed or paused. Leaving the new selection alone.")
                return
            errors.append(state.position - (state.sampled - start))
            await clock.sleep(.08)
        error = statistics.median(errors)
        log(f"NYE      Spotify position error {error:+.3f}s (+ ahead of midnight)")
        if abs(error) > MAX_ERROR:
            if deadline == -14 or clock.now() >= -15:
                log("WARNING: Eagle Rock outside timing tolerance. No seek during the count.")
            else:
                await desktop.seek(clock.now() - start + .04)  # half a typical Apple event round-trip


async def handover(clock, mode, latency, log=print, *, desktop=None, load=load_local, playlist=None,
                   saved_volume=None):
    """One fade, one launch. Relinking the projector never starts another copy.
    saved_volume: a file that remembers Spotify's volume while it is turned down, in case this process is killed."""
    if mode not in ("local", "spotify"):
        return
    desktop = desktop or Desktop(clock)
    log(f"NYE      {mode} armed. Eagle Rock first kick at {song.DROP:.3f}s targets midnight.")
    await clock.sleep_until(-song.DROP - song.QUIET_LEAD - CHECK_LEAD)
    start = -song.DROP - latency()
    fade_start = start - song.QUIET_LEAD - FADE
    late = clock.now() > fade_start
    if late:
        # Spotify is its own app and plays on through a restart. The MP3 lives in this process and
        # dies with it, so a restarted night has to pick the recording up where it should be by now.
        if mode != "local" or clock.now() >= start + song.DURATION - 1:
            log("NYE      handover window passed. Leaving playback alone.")
            return
        log(f"NYE      restarted at T{clock.now():+.1f}s. Rejoining Eagle Rock on the clock.")
    player = None
    held = None
    context = None
    if playlist:
        try:
            context = firefly_context(playlist)
            log(f"NYE      Firefly ready in playlist, {RETURN_DELAY:g}s after Eagle Rock ends.")
        except (OSError, ValueError) as error:
            log(f"WARNING: NYE playlist unavailable ({error}). Firefly will need a manual start.")
    original = None
    restore = None
    volume = _saved_volume(saved_volume) if late else None
    ends = start + song.DURATION - 1
    warned = False
    try:
        # The Mac's audio clock owns the countdown. No Spotify request, including
        # a slow first read, gets to delay the direct file or cancel its player.
        # Spotify is left playing until the file is scheduled: better the playlist than silence.
        while True:
            try:
                player = await asyncio.to_thread(load)
                if not await asyncio.to_thread(player.prepareToPlay):
                    raise RuntimeError("Mac could not prepare the MP3")
                if mode == "local":
                    _local(clock, player, start, log)
                break
            except Exception as error:
                player = None
                if mode != "local":
                    log(f"NYE      MP3 backup unavailable ({error})")
                    break
                if clock.now() >= ends:
                    raise
                if not warned:
                    warned = True
                    log(f"WARNING: MP3 not ready ({error}). Trying again every second. Spotify is left alone.")
                await clock.sleep(RETRY)
        recording = _Recording(clock, player, start, log)
        warned = False
        while True:  # one pass on a normal night. In local mode a Spotify error is tried again.
            try:
                state = await desktop.read()
                original = original or state
                if volume is None:
                    volume = await desktop.volume()
                if player is not None and volume > 0:
                    player.setVolume_(volume / 100)
                await clock.sleep_until(fade_start)
                restore = volume
                _save_volume(saved_volume, volume)
                if state.playing and not late and clock.now() < fade_start + FADE:
                    log(f"NYE      fading Spotify at T{clock.now():+.3f}s")
                    for step in range(1, 21):
                        await clock.sleep_until(fade_start + FADE * step / 20)
                        await desktop.set_volume(round(volume * (20 - step) / 20))
                else:
                    await desktop.set_volume(0)
                paused = await _pause(clock, desktop, _no_log if warned else log)
                log(f"NYE      Spotify paused. {max(0, start - clock.now()):.2f}s until Eagle Rock.")
                if mode == "spotify":
                    try:
                        await _cue_spotify(clock, desktop, start, log)
                        await desktop.set_volume(volume)
                        await clock.sleep_until(start - .04)
                        await desktop.command("play")
                        await clock.sleep(.35)
                        state = await desktop.read()
                        if not (song.matches(state) and state.playing):
                            raise RuntimeError("Spotify failed to resume the cued track")
                        log("NYE      Spotify confirmed the local Eagle Rock track")
                    except (RuntimeError, subprocess.SubprocessError) as error:
                        if player is None:
                            raise
                        log(f"NYE      {error}. Switching to the MP3 on the same clock.")
                        _local(clock, player, start, log)
                        mode = "local"
                        paused = await _pause(clock, desktop, log)
                if mode == "local":
                    held = paused
                await desktop.set_volume(volume)
                restore = None
                _save_volume(saved_volume, None)
                break
            except Exception as error:
                if mode != "local":
                    raise
                # Leave any completed fade in place until the recording is over.
                # Never unwind the local player's lifetime on a Spotify failure.
                if not warned:
                    warned = True
                    log(f"WARNING: Spotify handover failed ({error}). MP3 scheduled. Still trying to pause Spotify. "
                        "Pause Spotify on your phone if you still hear it.")
                held = original
                if clock.now() >= ends:
                    break
                recording.keep()
                await clock.sleep(RETRY)

        if mode == "spotify":
            await _check(clock, desktop, start, log)
            if not context:
                return
            # Guard the end of the optional URI path against queue auto-advance.
            # Only pause our own recording, never a replacement selected by the DJ.
            await clock.sleep_until(start + song.DURATION - .04)
            await desktop.command(f'if (id of current track) is "{song.URI}" then pause')
        else:
            # A device change can invalidate a previously accepted schedule, or stop the file part way.
            await clock.sleep_until(max(start, clock.now()) + .5)
            while clock.now() < ends:
                recording.keep()
                await clock.sleep(RETRY)
        if playlist and not context:
            # Keep the local player alive until the end even if the snapshot failed.
            await clock.sleep_until(start + song.DURATION)
            return
        await clock.sleep_until(start + song.DURATION + RETURN_DELAY)
        try:
            if restore is not None:
                await desktop.set_volume(restore)
                restore = None
                _save_volume(saved_volume, None)
            if original is not None:
                await _return_music(clock, desktop, original, held, context, log)
            elif context:
                log("WARNING: Spotify unavailable at fade. Start Firefly manually.")
        except Exception as error:
            log(f"WARNING: Could not return to Spotify ({error}). Check playback.")
    except Exception as error:
        log(f"WARNING: NYE audio failed ({error}). Countdown continues on the clock.")
    finally:
        if player is not None:
            player.stop()
        if restore is not None:
            try:
                await desktop.set_volume(restore)
                _save_volume(saved_volume, None)
            except Exception as error:
                log(f"WARNING: Check Spotify volume, could not restore {restore} ({error})")


if __name__ == "__main__":
    import argparse
    import time

    from lightelf.show import ShowClock

    parser = argparse.ArgumentParser(description="Rehearse the real music handover without a projector.")
    parser.add_argument("--rehearse", type=float, required=True, metavar="SECONDS",
                        help="seconds from now to mock midnight (at least 90)")
    parser.add_argument("--source", choices=("spotify", "local"), default="spotify")
    parser.add_argument("--audio-latency", type=float, default=.06)
    args = parser.parse_args()
    if args.rehearse < 90:
        parser.error("allow at least 90 seconds for preparation, fade and quiet lead-in")
    clock = ShowClock(time.time() + args.rehearse)

    async def rehearsal():
        async def announce():
            await clock.sleep_until(0)
            print("MIDNIGHT", flush=True)

        await asyncio.gather(handover(clock, args.source, lambda: args.audio_latency, playlist=PLAYLIST), announce())

    asyncio.run(rehearsal())
