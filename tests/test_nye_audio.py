"""Rehearse the music handover against a show clock. No OS playback or BLE."""

import asyncio
import tempfile
from pathlib import Path
import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from lightelf.nye_audio import FIREFLY_ID, handover, playlist_pool
from lightelf.spotify import PlayerState, parse, SEP
from shows import eagle_rock as song
from tools import night


class Clock:
    def __init__(self, t=-900):
        self.t = t

    def now(self):
        return self.t

    async def sleep_until(self, t):
        self.t = max(t, self.t)

    async def sleep(self, duration):
        self.t += duration


class Spotify:
    def __init__(self, clock):
        self.clock = clock
        self.track = "old"
        self.playing = True
        self.anchor = -920
        self.delay = .04
        self.levels = []
        self.volume_times = []
        self.pauses = []
        self.seeks = []
        self.launches = []
        self.reject = False

    async def read(self):
        t = self.clock.now()
        return PlayerState(self.playing, self.track, duration=song.DURATION, sampled=t,
                           position=t - self.anchor, status="playing" if self.playing else "paused")

    async def volume(self):
        return 63

    async def set_volume(self, n):
        self.levels.append(n)
        self.volume_times.append(self.clock.now())

    async def command(self, action):
        if action == "pause":
            self.pauses.append(self.clock.now())
        self.playing = action == "play"
        if self.playing:
            self.anchor = self.clock.now() + self.delay

    async def launch(self):
        self.launches.append(self.clock.now())
        if not self.reject:
            self.track, self.playing = song.URI, True
            self.anchor = self.clock.now() + self.delay

    async def seek(self, position):
        if position:
            self.seeks.append(self.clock.now())
        self.anchor = self.clock.now() + .04 - position


class AudioTest(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.app = Spotify(self.clock)
        self.log = []
        self.player = Mock()
        self.player.deviceCurrentTime.side_effect = lambda: self.clock.now() + 500
        self.player.currentTime.side_effect = lambda: self.clock.now() + song.DROP + .06

    def perform(self, mode="spotify"):
        asyncio.run(handover(self.clock, mode, lambda: .06, self.log.append,
                             desktop=self.app, load=lambda: self.player))

    def test_match_spotify_local_metadata_only(self):
        uri = ("spotify:local:Fred+again+.+.::Fred+again..+%26+Anderson+.Paak+-+places+to+be+"
               "%28Eagle+Rock%2C+16th+April+2024%29+feat+Chika:316")
        for other in (uri, "spotify:track:316", "spotify:local:another::track:316"):
            state = parse(SEP.join(("playing", other, song.TITLE, song.ARTIST, "316232", "5.13")), 7)
            self.assertEqual(song.matches(state), other == uri)
            state.duration = 157
            self.assertFalse(song.matches(state))

    def test_fade_restore_and_wired_latency(self):
        self.perform()
        self.assertEqual(len(self.app.launches), 1)
        self.assertAlmostEqual(self.app.anchor + .06, -59.46)
        self.assertEqual(self.app.levels[:20], sorted(self.app.levels[:20], reverse=True))
        self.assertEqual(self.app.levels[19], 0)
        self.assertEqual(self.app.levels[-1], 63)
        self.assertEqual(self.app.seeks, [])
        self.player.playAtTime_.assert_not_called()

    def test_fifteen_seconds_quiet_before_both_playback_paths(self):
        for mode in ("local", "spotify"):
            with self.subTest(mode=mode):
                self.setUp()
                self.perform(mode)
                muted = self.app.volume_times[self.app.levels.index(0)]
                self.assertAlmostEqual(muted, -74.52)
                self.assertAlmostEqual(self.app.pauses[0], muted)
                if mode == "local":
                    start = self.player.playAtTime_.call_args.args[0] - 500
                    self.player.setCurrentTime_.assert_called_once_with(0)
                else:
                    start = self.app.anchor
                self.assertAlmostEqual(start - muted, 15)
                self.assertAlmostEqual(start + .06 + song.DROP, 0)

    def test_joining_during_quiet_window_leaves_playback_alone(self):
        self.clock.t = -70
        self.perform("local")
        self.assertFalse(self.app.levels or self.app.pauses)
        self.player.playAtTime_.assert_not_called()

    def test_stale_playing_reports_do_not_cancel_the_countdown_track(self):
        async def delayed_read():
            if self.app.pauses and self.clock.now() < self.app.pauses[0] + .55:
                self.assertFalse(any("Spotify paused" in line for line in self.log))
                self.assertEqual(self.app.levels[-1], 0)
                return PlayerState(True, self.app.track, status="playing")
            return await Spotify.read(self.app)

        self.app.read = delayed_read
        self.check_firefly("local")
        self.assertEqual(len(self.app.pauses), 1)
        self.player.setCurrentTime_.assert_called_once_with(0)
        self.assertAlmostEqual(self.player.playAtTime_.call_args.args[0] - 500, -59.52)
        self.assertTrue(any("Spotify paused" in line for line in self.log))

    def test_lost_pause_retries_after_a_delay(self):
        async def ignore_first(action):
            if action == "pause" and not self.app.pauses:
                self.app.pauses.append(self.clock.now())
                return
            await Spotify.command(self.app, action)

        self.app.command = ignore_first
        self.perform("local")
        self.assertEqual(len(self.app.pauses), 2)
        self.assertGreaterEqual(self.app.pauses[1] - self.app.pauses[0], .5)
        self.assertAlmostEqual(self.player.playAtTime_.call_args.args[0] - 500, -59.52)

    def test_persistent_spotify_playback_does_not_cancel_the_mp3(self):
        async def ignore_pause(action):
            self.assertEqual(action, "pause")
            self.app.pauses.append(self.clock.now())

        self.app.command = ignore_pause
        self.perform("local")
        self.assertFalse(any("Spotify paused" in line for line in self.log))
        self.assertTrue(any("Spotify did not pause" in line and "phone" in line for line in self.log))
        self.assertEqual(self.app.levels[-2:], [0, 63])
        self.assertGreaterEqual(self.app.volume_times[-1], song.DURATION - song.DROP - .06 + 10)
        self.assert_on_time_file()

    def assert_on_time_file(self):
        self.player.playAtTime_.assert_called_once()
        self.assertAlmostEqual(self.player.playAtTime_.call_args.args[0] - 500, -59.52)
        self.player.setCurrentTime_.assert_called_once_with(0)
        self.assertGreaterEqual(self.clock.now(), song.DURATION - song.DROP - .06)
        self.assertTrue(any("MP3 position error" in line for line in self.log))

    def test_mp3_is_scheduled_before_first_spotify_read_even_if_spotify_is_closed(self):
        async def unavailable():
            self.player.playAtTime_.assert_called_once()
            await self.clock.sleep(30)
            raise RuntimeError("not running")

        self.app.read = unavailable
        self.perform("local")
        self.assertTrue(any("not running" in line for line in self.log))
        self.assert_on_time_file()
        self.assertEqual(self.app.levels, [])

    def test_spotify_failures_cannot_stop_scheduled_local_file(self):
        async def fail(*args):
            raise TimeoutError("Spotify timed out")

        for method in ("volume", "set_volume", "command"):
            with self.subTest(method=method):
                self.setUp()
                setattr(self.app, method, fail)
                self.perform("local")
                self.assert_on_time_file()
                self.assertTrue(any("Pause Spotify on your phone" in line for line in self.log))

    def test_muted_spotify_does_not_mute_the_countdown_file(self):
        async def muted():
            return 0

        self.app.volume = muted
        self.perform("local")
        self.player.setVolume_.assert_not_called()
        self.assert_on_time_file()

    def test_missed_device_start_rejoins_at_elapsed_position(self):
        self.player.isPlaying.side_effect = [False, True]
        self.perform("local")
        self.assertEqual(self.player.playAtTime_.call_count, 2)
        offset = self.player.setCurrentTime_.call_args.args[0]
        retry = self.player.playAtTime_.call_args.args[0] - 500
        self.assertGreater(offset, 0)
        self.assertAlmostEqual(retry - offset + song.DROP + .06, 0)

    def test_slow_spotify_corrects_once_before_the_count(self):
        self.app.delay = .73
        self.perform()
        self.assertEqual(len(self.app.seeks), 1)
        self.assertLess(self.app.seeks[0], -15)
        self.assertAlmostEqual(self.app.anchor + .06, -59.46)

    def test_relaunch_does_not_restart_audio(self):
        self.clock.t = -50
        self.perform()
        self.assertFalse(self.app.launches or self.app.levels)
        self.player.playAtTime_.assert_not_called()

    def test_firefly_after_ten_seconds_in_playlist_context(self):
        for mode in ("local", "spotify"):
            with self.subTest(mode=mode):
                self.setUp()
                self.check_firefly(mode)

    def check_firefly(self, mode):
        from shows.night import COUNTDOWN_END
        previous, other, context = "A" * 22, "2s9C5THb9llwyVXtjveV4E", "C" * 22
        self.app.track = previous
        starts = []
        command = self.app.command

        async def play(action):
            if action.startswith("play track"):
                starts.append((self.clock.now(), action, self.app.levels[-1]))
                self.app.track, self.app.playing = other, True
            else:
                await command(action)

        self.app.command = play
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tracks"
            path.write_text(f"{context}\n{previous}\n{'B' * 22}\n{other}\n{'D' * 22}\n")
            asyncio.run(handover(self.clock, mode, lambda: .06, self.log.append,
                                 desktop=self.app, load=lambda: self.player, playlist=path))
        self.assertEqual(len(starts), 1)
        start, action, level = starts[0]
        self.assertEqual(action, f'play track "spotify:track:{other}" in context "spotify:playlist:{context}"')
        self.assertAlmostEqual(start, song.DURATION - song.DROP - .06 + 10)
        self.assertEqual(level, 0)
        self.assertEqual(self.app.levels[-21:], sorted(self.app.levels[-21:]))
        self.assertEqual(self.app.levels[-1], 63)
        self.assertGreater(start, COUNTDOWN_END)
        self.assertIn("playlist playing Firefly", self.log[-1])

    def test_missing_firefly_does_not_substitute_a_different_track(self):
        with patch("lightelf.nye_audio.playlist_pool", return_value=("C" * 22, ("B" * 22,))):
            asyncio.run(handover(self.clock, "local", lambda: .06, self.log.append,
                                 desktop=self.app, load=lambda: self.player, playlist=True))
        self.assertTrue(any("manual start" in line for line in self.log))
        self.assertFalse(self.app.playing)
        self.assertEqual(self.app.track, "old")
        self.assertGreaterEqual(self.clock.now(), song.DURATION - song.DROP - .06)
        self.player.playAtTime_.assert_called_once()

    def test_reject_untrusted_playlist_ids(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "tracks"
            path.write_text('C' * 22 + '\ninvalid"')
            with self.assertRaises(ValueError):
                playlist_pool(path)

    def test_manual_selection_wins_over_the_playlist(self):
        async def change():
            if self.clock.now() > 265:  # the DJ intervened during the ten-second gap
                self.app.track, self.app.playing = "another", True
            return await Spotify.read(self.app)

        self.app.read = change
        with patch("lightelf.nye_audio.playlist_pool", return_value=("C" * 22, (FIREFLY_ID,))):
            asyncio.run(handover(self.clock, "local", lambda: .06, self.log.append,
                                 desktop=self.app, load=lambda: self.player, playlist=True))
        self.assertIn("Leaving", self.log[-1])
        self.assertEqual(self.app.track, "another")
        self.assertEqual(len(self.app.levels), 21)

    def test_direct_mp3_and_rejected_uri_keep_the_same_drop(self):
        for mode in ("spotify", "local"):
            with self.subTest(mode=mode):
                self.setUp()
                self.app.reject = True
                self.perform(mode)
                scheduled = self.player.playAtTime_.call_args.args[0] - 500
                offset = self.player.setCurrentTime_.call_args.args[0]
                self.assertAlmostEqual(scheduled - offset + song.DROP + .06, 0)
                self.assertEqual(offset, 0)
                self.assertTrue(self.app.playing)
                self.assertEqual(self.app.levels[-1], 63)
                self.assertTrue(any("MP3 position error" in line for line in self.log))
                self.assertIn("resumed Spotify", self.log[-1])

    def test_paused_spotify_is_cued_silently(self):
        self.app.playing = False
        self.perform()
        self.assertEqual(self.app.levels[0], 0)
        self.assertAlmostEqual(self.app.anchor + .06, -59.46)

    def test_quiet_window_absorbs_slow_uri_rejection(self):
        async def slow_rejection():
            await self.clock.sleep(2)
            raise RuntimeError("track unavailable")

        self.app.launch = slow_rejection
        self.perform()
        self.player.setCurrentTime_.assert_called_once_with(0)
        self.assertAlmostEqual(self.player.playAtTime_.call_args.args[0] - 500, -59.52)

    def test_late_fallback_joins_elapsed_position(self):
        async def late_rejection():
            await self.clock.sleep(song.QUIET_LEAD + 2)
            raise RuntimeError("track unavailable")

        self.app.launch = late_rejection
        self.perform()
        elapsed = self.player.setCurrentTime_.call_args.args[0]
        scheduled = self.player.playAtTime_.call_args.args[0] - 500
        self.assertGreater(elapsed, 0)
        self.assertAlmostEqual(scheduled - elapsed + song.DROP + .06, 0)

    def test_fade_failure_restores_original_volume(self):
        original = self.app.set_volume

        async def fail(level):
            if level < 30:
                raise RuntimeError("disconnected")
            await original(level)

        self.app.set_volume = fail
        self.perform()
        self.assertEqual(self.app.levels[-1], 63)
        self.assertFalse(self.app.launches)
        self.assertIn("disconnected", self.log[-1])

    def test_unavailable_audio_device_does_not_silence_spotify(self):
        self.player.prepareToPlay.return_value = False
        self.perform("local")
        self.assertTrue(self.app.playing)
        self.assertFalse(self.app.levels)
        self.player.playAtTime_.assert_not_called()

    def test_rehearsals_and_dry_runs_do_not_take_over_spotify(self):
        base = dict(send=True, simulate=False, play=None, plan="shows.night", spotify=True,
                    rehearse=None, at=None, nye_audio=None)
        with patch.object(night.settings, "NYE_AUDIO", "spotify"):
            self.assertEqual(night.countdown_source(SimpleNamespace(**base)), "spotify")
            for change in (dict(send=False), dict(at="23:55"), dict(rehearse=900), dict(simulate=True),
                           dict(spotify=False), dict(play="run"), dict(plan="tests.stub_plan"), dict(nye_audio="off")):
                self.assertEqual(night.countdown_source(SimpleNamespace(**(base | change))), "off")
            rehearsal = SimpleNamespace(**(base | dict(nye_audio="local", rehearse=900)))
            self.assertEqual(night.countdown_source(rehearsal), "local")
