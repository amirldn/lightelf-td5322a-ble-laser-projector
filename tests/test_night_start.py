"""Starting and restarting the real night, offline: one copy at a time, the checks before it, and a quick return
when it restarts in the countdown. Nothing is sent, played or changed."""

from __future__ import annotations

import asyncio
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from lightelf import live, music
from lightelf.spotify import FakePlayer
from shows import night as plan_module
from tests.test_music import LIB, play
from tools import night, preflight

ROOT = Path(__file__).resolve().parent.parent


class OneCopy(unittest.TestCase):
    HOLD = ("import sys, os; from pathlib import Path; from tools import night; night.LOG_DIR = Path(sys.argv[1]); "
            "h = night.claim_the_laser(); print('claimed', flush=True); sys.stdin.readline(); "
            "{after}")

    def start(self, folder, after="pass"):
        return subprocess.Popen([sys.executable, "-c", self.HOLD.format(after=after), folder], cwd=ROOT, text=True,
                                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

    def test_a_second_copy_is_refused_until_the_first_one_ends(self):
        with tempfile.TemporaryDirectory() as folder, patch.object(night, "LOG_DIR", Path(folder)):
            first = self.start(folder)
            self.assertEqual(first.stdout.readline().strip(), "claimed")
            with self.assertRaises(SystemExit) as refused:
                night.claim_the_laser()
            self.assertIn("another window", str(refused.exception))
            first.kill()                                      # even a killed night leaves nothing behind
            first.communicate()
            night.claim_the_laser().close()

    def test_a_restart_in_place_can_claim_it_again(self):
        """relaunch_after_crash and Apply changes use execv: the same process must not lock itself out."""
        with tempfile.TemporaryDirectory() as folder:
            again = ("os.execv(sys.executable, [sys.executable, '-c', \"import sys; from pathlib import Path; "
                     "from tools import night; night.LOG_DIR = Path(sys.argv[1]); night.claim_the_laser(); "
                     "print('claimed again')\", sys.argv[1]])")
            out, err = self.start(folder, again).communicate("\n", timeout=30)
            self.assertIn("claimed again", out, err)

    def test_an_unwritable_folder_does_not_stop_the_night(self):
        with patch.object(night, "LOG_DIR", Path("/dev/null/logs")), redirect_stdout(io.StringIO()) as out:
            self.assertIsNone(night.claim_the_laser())
        self.assertIn("WARNING", out.getvalue())


class RestartInTheCountdown(unittest.TestCase):
    def test_song_shows_wait_only_in_the_countdown(self):
        plan = plan_module.NightPlan()
        start, end = plan.lock_windows()[0]
        for t in (plan_module.LASER_START, -3600, start - 31, end, 3600):
            self.assertIsNone(night.songs_wait(plan, t), t)
        for t in (start - 20, -300, -10, 0, 100, end - 1):
            at = night.songs_wait(plan, t)
            self.assertTrue(end - 10 < at < end, t)           # after the last look, before Firefly

    def test_the_songs_are_not_built_first(self):
        args = SimpleNamespace(spotify=True, play=None, audio_latency=.06)
        with patch.object(night, "song_library", side_effect=AssertionError("built too early")):
            layer = night.music_layer(args, live.VirtualClock(-30), lambda m: None, plan_module, later=True)
        self.assertEqual((layer.next_poll, layer.latency), (float("inf"), .06))

    def test_countdown_plays_and_the_next_song_gets_its_show(self):
        class Clock(live.VirtualClock):
            async def sleep_until(self, t):                    # wait for the runner to move the time on
                while self.now() < t:
                    await asyncio.sleep(0)

        clock = Clock(-20.0)
        plan = plan_module.NightPlan()
        logs = []
        player = FakePlayer(clock, [play(266.8)])
        layer = music.MusicLayer(player, lambda state: None, log=logs.append)
        layer.next_poll = float("inf")
        link = live.SimLink(clock, connect_seconds=1.0)
        runner = live.LiveRunner(plan, clock, link, log=logs.append, end=300, music=layer)

        async def go():
            task = asyncio.create_task(night.songs_after_countdown(runner, night.songs_wait(plan, clock.now()),
                                                                   SimpleNamespace(spotify=True), logs.append))
            step = runner._step

            async def yielding(now):                           # virtual time never waits, so let the build in
                await asyncio.sleep(.001 if now > 255 else 0)
                await step(now)

            runner._step = yielding
            await runner.run()
            await task

        with patch.object(night, "song_library", return_value=LIB):
            asyncio.run(go())
        landed = [s.cue.label for s in runner.timeline if s.source == "hard" and s.t > -10]
        planned = [c.label for c in runner.hard if -10 < c.at < 263]
        self.assertEqual(landed[:len(planned)], planned)
        songs = [s for s in runner.timeline if s.source.startswith("song")]
        self.assertTrue(songs)
        self.assertLess(songs[0].t, 266.8 + 5)

    def test_a_broken_song_library_leaves_the_fill_playing(self):
        layer = SimpleNamespace(next_poll=float("inf"))
        clock = SimpleNamespace(sleep_until=lambda t: asyncio.sleep(0), now=lambda: 260)
        logs = []
        with patch.object(night, "song_library", side_effect=OSError("disk")):
            asyncio.run(night.songs_after_countdown(SimpleNamespace(clock=clock, music=layer), 258, None, logs.append))
        self.assertIn("could not build", logs[0])
        self.assertEqual(layer.next_poll, float("inf"))

    def test_repeated_crashes_near_midnight_never_wait_long(self):
        for t, expected in ((-3600, 30), (-300, 2), (-5, 2), (200, 2), (3600, 30)):
            slept = []
            with (patch.dict(night.CRASH, {"started": time.monotonic(), "log": lambda m: None,
                                           "snapshot": lambda: {"t": t, "midnight_epoch": 0}}),
                  patch.dict(os.environ, {night.CRASHES_ENV: "6"}), patch.object(night.time, "sleep", slept.append),
                  patch.object(night.os, "execv")):
                night.relaunch_after_crash(RuntimeError("boom"))
            self.assertEqual(slept, [expected], t)


class Preflight(unittest.TestCase):
    def device(self, name, transport):
        return [{"_name": "Other"}, {"_name": name, "coreaudio_default_audio_output_device": "spaudio_yes",
                                     "coreaudio_device_transport": f"coreaudio_device_type_{transport}"}]

    def test_sound_output(self):
        self.assertIsNone(preflight.output_problem(self.device("External Headphones", "builtin"))[0])
        self.assertIsNone(preflight.output_problem(self.device("USB Audio", "usb"))[0])
        for name, transport in (("MacBook Pro Speakers", "builtin"), ("AirPods", "bluetooth"),
                                ("Living Room", "airplay"), ("BlackHole 2ch", "virtual")):
            self.assertIn(name, preflight.output_problem(self.device(name, transport))[0])
        self.assertTrue(preflight.output_problem([])[0])

    def test_volume(self):
        for text, bad in (("output volume:56, output muted:false", False), ("output volume:8, output muted:false", True),
                          ("output volume:56, output muted:true", True),
                          ("output volume:missing value, output muted:missing value", False)):
            self.assertEqual(preflight.volume_problem(text)[0] is not None, bad, text)

    def test_every_check_is_reported_and_none_can_crash_it(self):
        def broken():
            raise OSError("no such tool")

        with redirect_stdout(io.StringIO()) as out:
            self.assertEqual(preflight.main([lambda: (None, "fine"), broken]), 1)
            self.assertEqual(preflight.main([lambda: (None, "fine")]), 0)
        self.assertIn("ok  fine", out.getvalue())
        self.assertIn("!!  Could not check broken (no such tool)", out.getvalue())

    def test_the_start_file_runs_the_real_night_with_its_music(self):
        text = (ROOT / "Start-NYE.command").read_text()
        command = re.search(r"-m tools\.night (.*)", text)[1].split()
        self.assertEqual(command, ["--send", "--spotify", "--audio-latency", "0.06", "--govee", "off"])
        self.assertTrue(os.access(ROOT / "Start-NYE.command", os.X_OK))
        self.assertEqual(subprocess.run(["zsh", "-n", str(ROOT / "Start-NYE.command")]).returncode, 0)


if __name__ == "__main__":
    unittest.main()
