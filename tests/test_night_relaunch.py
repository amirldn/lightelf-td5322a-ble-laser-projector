"""A crash on the night relaunches it in place, where it was. Nothing is executed or slept for real."""

from __future__ import annotations

import json
import os
import time
import unittest
from unittest import mock

from tools import night


class Relaunch(unittest.TestCase):
    def setUp(self):
        self.saved = dict(night.CRASH)
        for key in (night.CRASHES_ENV, night.RESUME_ENV):
            os.environ.pop(key, None)

    def tearDown(self):
        night.CRASH.clear()
        night.CRASH.update(self.saved)
        for key in (night.CRASHES_ENV, night.RESUME_ENV):
            os.environ.pop(key, None)

    def crash(self):
        lines, slept, execs = [], [], []
        night.CRASH["log"] = lines.append
        with mock.patch.object(night.time, "sleep", slept.append), \
                mock.patch.object(night.os, "execv", lambda exe, argv: execs.append(argv)):
            try:
                raise RuntimeError("boom")
            except RuntimeError as error:
                night.relaunch_after_crash(error)
        return lines, slept, execs

    def test_a_crash_restarts_the_same_night_where_it_was(self):
        night.CRASH["started"] = time.monotonic()
        night.CRASH["snapshot"] = lambda: {"midnight_epoch": 123.0, "t": -50.0, "panicked": True, "settings": {"e": "e 4"}}
        lines, slept, execs = self.crash()
        self.assertEqual(len(execs), 1)
        self.assertIn("tools.night", execs[0])
        state = json.loads(os.environ[night.RESUME_ENV])
        self.assertEqual((state["midnight_epoch"], state["panicked"], state["settings"]), (123.0, True, {"e": "e 4"}))
        self.assertTrue([m for m in lines if "RuntimeError: boom" in m])       # the traceback is in the log
        self.assertTrue([m for m in lines if "THE NIGHT CRASHED" in m])
        self.assertEqual(slept, [2])

    def test_crashes_in_a_row_wait_longer_but_a_quiet_run_starts_again_at_one(self):
        night.CRASH["started"] = time.monotonic()
        os.environ[night.CRASHES_ENV] = "6"
        _, slept, _ = self.crash()
        self.assertEqual(slept, [30])                                         # capped
        night.CRASH["started"] = time.monotonic() - night.CRASH_QUIET - 1
        _, slept, _ = self.crash()
        self.assertEqual(slept, [2])


class ApplyRestart(unittest.TestCase):
    def test_apply_keeps_panic_and_the_settings(self):
        """Apply changes restarts in place: a laser panicked meanwhile stays off, and the settings come back."""
        import asyncio
        from types import SimpleNamespace
        from tools import console

        made, execs = {}, []

        class Phone:
            def __init__(self, runner, loop, **kw):
                made.update(kw)
            def start(self):
                return True

        class Link:
            async def close(self):
                pass

        runner = SimpleNamespace(clock=SimpleNamespace(midnight_epoch=123.0, now=lambda: -50.0), link=Link(),
                                 panicked=False, restored=[])
        runner.restore_settings = runner.restored.extend

        async def go():
            night.start_console(SimpleNamespace(console=0, plan=None), runner, lambda m: None,
                                {"settings": {"e": "e 4"}})
            runner.panicked = True                       # "!" pressed while the check ran
            await made["restart"]({"e": "e 4"})
        with mock.patch.object(console, "Console", Phone), \
                mock.patch.object(night.os, "execv", lambda exe, argv: execs.append(argv)):
            asyncio.run(go())
        self.assertEqual(runner.restored, ["e 4"])
        self.assertEqual(len(execs), 1)
        state = json.loads(os.environ.pop(night.RESUME_ENV))
        self.assertEqual((state["midnight_epoch"], state["panicked"], state["settings"]), (123.0, True, {"e": "e 4"}))
