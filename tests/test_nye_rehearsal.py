"""Exercise the rehearsal command on the real plan without touching the room."""

import asyncio
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import live
from lightelf.protocol import power_command
from shows.night import COUNTDOWN_END
from tools import night


class Rehearsal(unittest.TestCase):
    def test_stops_after_the_last_hold(self):
        self.run_rehearsal(audio=False)

    def test_delayed_playlist_return_survives_normal_laser_shutdown(self):
        self.run_rehearsal(audio=True)

    def run_rehearsal(self, audio):
        class RehearsalClock(live.VirtualClock):
            def resync(self):
                self.t = 1000 - self.midnight_epoch
                return 0

        clock = RehearsalClock(-120)
        link = live.SimLink(clock, connect_seconds=1.75)
        args = ["night", "--send", "--address", "sim", "--at", "23:58",
                "--govee", "off", "--countdown-only"]
        completed = []

        async def delayed_return(*args, **kwargs):
            while clock.now() < COUNTDOWN_END:
                await asyncio.sleep(0)
            await clock.sleep(4)
            completed.append(clock.now())

        if audio:
            args.extend(["--spotify", "--nye-audio", "local"])
        with (tempfile.TemporaryDirectory() as logs,
              patch.object(night, "LOG_DIR", Path(logs)),
              patch.dict(night.CRASH),
              patch.object(night, "take_resume", return_value=None),
              patch.object(night, "start_operator_thread"),
              patch.object(night, "keep_awake"),
              patch.object(night, "watch_power"),
              patch.object(night, "music_layer", return_value=None),
              patch("lightelf.nye_audio.handover", delayed_return),
              patch.object(night.time, "time", return_value=1000),
              patch.object(night, "relaunch_after_crash", side_effect=AssertionError),
              patch.object(night.show, "ShowClock", return_value=clock),
              patch.object(live, "BleLink", return_value=link),
              patch("sys.argv", args),
              patch("sys.stdout", new_callable=io.StringIO) as out):
            night.main()
        start, end, command = link.sent[-1]
        self.assertEqual(command, power_command(False, cmd_new_type=False))
        self.assertAlmostEqual(start, COUNTDOWN_END)
        self.assertLess(end, COUNTDOWN_END + 1)
        self.assertIn("end of the night: laser powered off", out.getvalue())
        self.assertIn("hard     2:00 [static]", out.getvalue())
        self.assertIn("hard     Chip · A-Knot inside the clock [", out.getvalue())
        # The five seconds before the requested start are connection time.
        self.assertNotIn("missed while", out.getvalue().split("hard     2:00 [static]")[-1])
        self.assertFalse(link.connected)
        if audio:
            self.assertEqual(len(completed), 1)
            self.assertGreater(completed[0], end)
        else:
            self.assertFalse(completed)

    def test_real_midnight_rejects_rehearsal_cutoff(self):
        with (patch("sys.argv", ["night", "--send", "--countdown-only"]),
              patch("sys.stderr", new_callable=io.StringIO) as err,
              patch.object(night, "perform") as perform,
              self.assertRaises(SystemExit)):
            night.main()
        self.assertIn("--countdown-only needs", err.getvalue())
        perform.assert_not_called()
