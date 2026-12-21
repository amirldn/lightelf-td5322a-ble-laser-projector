"""Bluetooth trouble on the night, offline: the laser link dropping, flapping, slow to come back, silently deaf,
the projector rebooting mid-song, panic on a bad link. Virtual clock and fake link with the real pacing; no
Bluetooth. What must always hold: nothing lands late (a cue that can't make it is skipped), the countdown lands
whenever the link is back in time, panic is never undone by the link, and after a reconnect the wall shows the
night's look again.

  .venv/bin/python -m unittest tests.test_bluetooth_faults -v
"""

from __future__ import annotations

import asyncio
import unittest
from dataclasses import replace

from lightelf import live, music, show
from lightelf.live import LiveRunner, SimLink, VirtualClock
from lightelf.protocol import power_command
from lightelf.show import blackout, frame
from lightelf.spotify import FakePlayer
from tests.stub_plan import StubPlan
from tests.test_live import countdown_like, digit
from tests.test_music import LIB, play

POWER_ON = power_command(True, cmd_new_type=False)
POWER_OFF = power_command(False, cmd_new_type=False)
LOCK = (-15.0, 30.0)


def night(start, end, *, plan=None, script=(), music_events=None, **link_faults):
    clock = VirtualClock(start, script=script)
    link = SimLink(clock, **{"connect_seconds": 0.0, **link_faults})
    logs: list[tuple[float, str]] = []
    log = lambda m: logs.append((clock.now(), m))
    layer = None
    if music_events is not None:
        LIB.log = log
        layer = music.MusicLayer(FakePlayer(clock, music_events), LIB.find, log=log)
    if plan is None:
        plan = StubPlan(hard=countdown_like, locks=[LOCK])
        plan.phase_at = lambda t: None
    runner = LiveRunner(plan, clock, link, log=log, end=end, music=layer)
    asyncio.run(runner.run())
    return runner, link, logs


def texts(logs, needle):
    return [(t, m) for t, m in logs if needle in m]


class CountdownUnderFire(unittest.TestCase):
    def assert_nothing_late(self, runner):
        for s in runner.timeline:
            if s.source == "hard":
                self.assertLessEqual(abs(s.late), show.LATE_TOLERANCE_SECONDS, f"{s.cue.label} landed {s.late:+.2f}s")

    def test_a_drop_at_any_moment_of_the_last_14_seconds(self):
        """Every drop time, every reconnect speed: never late, and midnight lands whenever the link is back in time."""
        for connect in (0.5, 2.0, 5.0):
            for tenth in range(-140, 0, 5):
                drop = tenth / 10
                with self.subTest(drop=drop, connect=connect):
                    runner, link, logs = night(-20.0, 10, drops=[drop], connect_seconds=connect)
                    self.assert_nothing_late(runner)
                    landed = {s.cue.label for s in runner.timeline if s.source in ("hard", "catch-up")}
                    if drop < -connect - 2.0:     # back with time to spare: midnight must land, on time
                        self.assertIn("zero", landed)

    def test_a_flapping_link_through_the_whole_countdown(self):
        """The link drops every 3 s for the whole final minute: never late, and most of the count still lands."""
        drops = [t / 1.0 for t in range(-14, 0, 3)]
        runner, link, logs = night(-20.0, 10, drops=drops, connect_seconds=0.8)
        self.assert_nothing_late(runner)
        self.assertGreaterEqual(link.opens, len(drops))
        digits = [s for s in runner.timeline if s.cue.label.startswith("digit") and s.source == "hard"]
        self.assertGreaterEqual(len(digits), 5)

    def test_reconnects_that_keep_failing_near_midnight_retry_fast(self):
        """20 failed attempts just before midnight: it retries every half second, shouts, and lands midnight once
        a connection holds."""
        runner, link, logs = night(-40.0, 10, fail_connects=20, connect_seconds=0.7)
        problems = sorted(t for t, _ in texts(logs, "link problem") + texts(logs, "LINK DOWN"))
        gaps = [b - a for a, b in zip(problems, problems[1:])]
        self.assertLessEqual(max(gaps), 0.5 + 0.7 + 0.01)    # half a second between attempts, plus the attempt
        self.assertTrue(texts(logs, "LINK DOWN 5x"))
        self.assert_nothing_late(runner)
        self.assertIn("zero", {s.cue.label for s in runner.timeline})

    def test_a_slow_reconnect_skips_the_lost_seconds_and_puts_up_the_right_one(self):
        """Back at T-4.5 after a drop at T-9: T-9..T-5 are gone (never shown late); the right digit is up again."""
        runner, link, logs = night(-20.0, 10, drops=[-9.0], connect_seconds=4.5)
        landed = [s.cue.label for s in runner.timeline if s.t > -9.0]
        for gone in ("digit 8", "digit 7", "digit 6", "digit 5"):
            self.assertNotIn(gone, landed)
        self.assertIn("zero", landed)
        self.assert_nothing_late(runner)


class DeafLink(unittest.TestCase):
    def test_a_deaf_link_is_found_by_two_missed_heartbeats(self):
        """The projector stops answering while macOS still thinks it's connected, during a held look (no traffic):
        the second missed heartbeat reconnects, and the look goes back up."""
        cues = lambda: [frame(10, "A", digit(1, 0).points, hold=600), blackout(900, "end")]
        plan = StubPlan(hard=cues, locks=[])
        plan.phase_at = lambda t: None
        runner, link, logs = night(0.0, 400, plan=plan, deaf=[(30.0, 200.0)])
        reconnect = texts(logs, "link problem")[0][0]
        self.assertLess(reconnect - 30.0, live.HEARTBEAT_EVERY + live.HEARTBEAT_RETRY + 2 * live.HEARTBEAT_TIMEOUT + 1)
        # while it stays deaf it keeps checking every ~20 s (not every minute), and the first answer after the deaf
        # window puts the look back: on the air, not lost
        problems = [t for t, _ in texts(logs, "link problem")]
        self.assertTrue(all(b - a < 3 * live.HEARTBEAT_RETRY + 3 * live.HEARTBEAT_TIMEOUT for a, b in zip(problems, problems[1:])))
        a_hex = [s for s in runner.timeline if s.cue.label == "A"][0].cue.commands[-1]
        arrived = [t for t, _, h in link.sent if h == a_hex]
        self.assertTrue([t for t in arrived if 200 <= t < 200 + 3 * live.HEARTBEAT_RETRY + 2 * live.HEARTBEAT_TIMEOUT])

    def test_one_lost_reply_is_not_a_lost_link(self):
        cues = lambda: [frame(10, "A", digit(1, 0).points, hold=600), blackout(900, "end")]
        plan = StubPlan(hard=cues, locks=[])
        plan.phase_at = lambda t: None
        runner, link, logs = night(0.0, 300, plan=plan, deaf=[(69.0, 71.0)])   # just the first heartbeat's reply
        self.assertEqual(len(texts(logs, "heartbeat: no reply")), 1)
        self.assertFalse(texts(logs, "link problem"))
        self.assertEqual(link.opens, 1)

    def test_macos_reporting_the_link_lost_reconnects_at_once(self):
        plan = StubPlan(hard=lambda: [blackout(900, "end")], locks=[])
        plan.phase_at = lambda t: None
        clock = VirtualClock(0.0)
        runner = LiveRunner(plan, clock, SimLink(clock, connect_seconds=0.0), log=lambda m: None, end=100)
        runner.link_up = True
        runner._dropped()
        self.assertFalse(runner.link_up)
        self.assertEqual(runner.commands.get_nowait(), "")                     # the loop is woken
        runner._dropped()                                                      # a second report changes nothing
        self.assertTrue(runner.commands.empty())

    def test_only_the_current_connection_counts_as_a_drop(self):
        """BleLink closing an old connection itself (to reconnect) must not look like a new drop."""
        link = live.BleLink("x")
        calls = []
        link.on_drop = lambda: calls.append(1)
        old, current = object(), object()
        link.client = current
        link._lost(old)
        self.assertEqual(calls, [])
        link._lost(current)
        self.assertEqual(calls, [1])


    def test_a_restored_look_keeps_its_hold(self):
        """A drop during a hard look's hold: the reconnect puts it back, and the fill leaves it up for the rest of
        its hold (not replaced a moment after being restored)."""
        plan = StubPlan(hard=lambda: [replace(digit(5, 100.0), hold=150.0),
                                      blackout(900, "end")], locks=[])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (10, 10), "energy": (1, 3)})()
        runner, link, logs = night(90.0, 300, plan=plan, drops=[110.0], connect_seconds=1.0)   # found by the heartbeat
        back = texts(logs, "link up")[1][0]
        restored = [s for s in runner.timeline if s.t >= back][0]
        self.assertEqual(restored.source, "catch-up")
        self.assertFalse([s for s in runner.timeline if back <= s.t < 250 and s.source == "soft"])
        self.assertTrue([s for s in runner.timeline if s.t >= 250 and s.source == "soft"])

    def test_a_drop_while_connecting_fails_that_attempt(self):
        """macOS drops the link during unlock/power-on: that attempt fails (and is retried) instead of counting as
        connected with a dead link nobody notices until the next heartbeat."""
        class Ble:
            is_connected = False

        class Client:
            profile_name, ble = "ff00", Ble()

            def __init__(self, *a, **k): pass
            async def __aenter__(self): return self
            async def __aexit__(self, *exc): pass
            async def unlock(self): return type("R", (), {"device_type": 0})()
            async def send(self, hex_command): pass

        async def known(address): return object()
        from unittest import mock
        from lightelf import client as client_module
        link = live.BleLink("x")
        link.sized = True
        with mock.patch.object(client_module, "LaserClient", Client), mock.patch.object(client_module, "known_device", known):
            with self.assertRaisesRegex(ConnectionError, "lost while connecting"):
                asyncio.run(link.open())
            self.assertIsNone(link.client)
            Ble.is_connected = True
            asyncio.run(link.open())
            self.assertIsNotNone(link.client)

    def test_a_stuck_write_counts_as_a_lost_link(self):
        class Stuck:
            async def send(self, hex_command):
                await asyncio.sleep(3600)
        from unittest import mock
        link = live.BleLink("x")
        link.client = Stuck()
        with mock.patch.object(live, "SEND_SLACK", 0.05):
            with self.assertRaises(TimeoutError):
                asyncio.run(link.send(POWER_ON))

    def test_unresponsive_reconnects_try_a_fresh_connection_then_discovery(self):
        from unittest import mock
        from lightelf import client as client_module

        known_device = object()
        routes = []
        writes = []

        class Client:
            profile_name = "ff00"
            ble = type("Ble", (), {"is_connected": True})()

            def __init__(self, address, *, device, on_disconnect):
                routes.append(device)
                self.attempt = len(routes)

            async def __aenter__(self): return self
            async def __aexit__(self, *exc): pass

            async def unlock(self):
                if self.attempt in (2, 3):
                    await asyncio.Future()
                return type("Reply", (), {"device_type": 0})()

            async def send(self, command): writes.append(command)

        async def check():
            link = live.BleLink("x")
            link.sized = True
            await link.open()
            for _ in range(2):
                started = asyncio.get_running_loop().time()
                with self.assertRaises(TimeoutError):
                    await link.open()
                self.assertLess(asyncio.get_running_loop().time() - started, .15)
                self.assertIsNone(link.client)
            await link.open(power_on=False)
            self.assertEqual(routes, [known_device, known_device, known_device, None])
            self.assertEqual(writes, [POWER_ON, POWER_OFF])

        with mock.patch.object(client_module, "LaserClient", Client), \
                mock.patch.object(client_module, "known_device", return_value=known_device), \
                mock.patch.object(live, "OPEN_TIMEOUT", .2), \
                mock.patch.object(live, "RECONNECT_STATUS_TIMEOUT", .01):
            asyncio.run(check())

    def test_quick_attempts_only_near_a_hard_cue_and_every_third_is_patient(self):
        """A 20 s attempt must not swallow midnight, but a slow projector still gets a full one."""
        from unittest import mock

        def attempts(start, fails):
            seen, original = [], live.SimLink.open

            async def opened(link, power_on=True, quick=False):
                seen.append(quick)
                await original(link, power_on, quick)

            with mock.patch.object(live.SimLink, "open", opened):
                night(start, start + 25, fail_connects=fails, connect_seconds=.1)
            return seen[:fails + 1]

        self.assertEqual(attempts(-12.0, 5), [True, True, False] * 2)
        self.assertEqual(attempts(-200.0, 2), [False] * 3)

    def test_the_quick_limit_reaches_the_bluetooth_library(self):
        from unittest import mock
        from lightelf import client as client_module

        limits = []

        class Client:
            def __init__(self, address, *, device, on_disconnect, **limit): limits.append(limit)
            async def __aenter__(self): raise TimeoutError
            async def __aexit__(self, *exc): pass

        async def check():
            for quick in (True, False):
                with self.assertRaises(TimeoutError):
                    await live.BleLink("x").open(quick=quick)

        with mock.patch.object(client_module, "LaserClient", Client), \
                mock.patch.object(client_module, "known_device", return_value=object()):
            asyncio.run(check())
        self.assertEqual(limits, [{"timeout": live.QUICK_CONNECT_TIMEOUT}, {}])


class HungInTheCountdown(unittest.TestCase):
    """Writes get no reply, so a projector that hangs while still connected used to go unnoticed to the end."""

    @staticmethod
    def gathering():
        # a look every 9 s, as in the real countdown's first minutes, then the usual last seconds
        return [frame(t, f"look {t}", digit(1, 0).points) for t in range(-120, -25, 9)] + countdown_like()

    def plan(self):
        plan = StubPlan(hard=self.gathering, locks=[(-125.0, 30.0)])
        plan.phase_at = lambda t: None
        return plan

    def test_a_hung_projector_is_reconnected_in_time_for_midnight(self):
        runner, link, logs = night(-130.0, 10, plan=self.plan(), deaf=[(-100.0, -45.0)], connect_seconds=1.0)
        self.assertGreaterEqual(link.opens, 2)
        zero = next(s for s in runner.timeline if s.cue.label == "zero")
        self.assertLess(abs(zero.late), 0.01)
        self.assertGreater(link.sent[-1][1], 0)

    def test_checks_never_cost_a_healthy_countdown_a_cue(self):
        runner, link, logs = night(-130.0, 10, plan=self.plan())
        hard = [s for s in runner.timeline if s.source == "hard"]
        self.assertEqual(len(hard), len(self.gathering()))
        self.assertLess(max(abs(s.late) for s in hard), 0.01)
        self.assertEqual(link.opens, 1)

    def test_a_check_that_times_out_still_leaves_the_next_cue_on_time(self):
        runner, link, logs = night(-130.0, 10, plan=self.plan(), deaf=[(-112.0, -106.0)])   # one lost reply only
        self.assertEqual(link.opens, 1)
        hard = [s for s in runner.timeline if s.source == "hard"]
        self.assertEqual(len(hard), len(self.gathering()))
        self.assertLess(max(abs(s.late) for s in hard), 0.01)

    def test_the_real_countdown_checks_early_and_never_in_the_last_minutes(self):
        from shows.night import NightPlan
        asked = []

        class Link(SimLink):
            async def heartbeat(self):
                asked.append(self.clock.now())
                await super().heartbeat()

        clock = VirtualClock(-640.0)
        link = Link(clock, connect_seconds=0.0)
        runner = LiveRunner(NightPlan(), clock, link, log=lambda m: None, end=262)
        asyncio.run(runner.run())
        lock = runner.locks[0]
        planned = [c for c in runner.hard if lock[0] <= c.at < lock[1]]
        hard = [s for s in runner.timeline if s.source == "hard"]
        self.assertEqual(len(hard), len(planned))
        self.assertLess(max(abs(s.late) for s in hard), 0.01)
        self.assertGreaterEqual(len([t for t in asked if t < -290]), 4)
        self.assertFalse([t for t in asked if -180 < t < 30])


class LastSwitchOff(unittest.TestCase):
    """The laser goes off at the end even if Bluetooth is down at that moment."""

    def finish(self, **faults):
        plan = StubPlan(hard=lambda: [blackout(10, "end")], locks=[])
        plan.phase_at = lambda t: None
        return night(0.0, 60.0, plan=plan, **faults)

    def test_link_lost_on_the_last_command(self):
        runner, link, logs = self.finish(drops=[59.9])
        self.assertEqual(link.sent[-1][2], POWER_OFF)
        self.assertTrue(texts(logs, "laser powered off"))

    def test_link_still_down_when_the_night_ends(self):
        runner, link, logs = self.finish(drops=[30.0], fail_connects=0, connect_seconds=20.0)
        self.assertEqual(link.sent[-1][2], POWER_OFF)

    def test_a_projector_that_never_comes_back_is_reported_and_the_program_still_ends(self):
        runner, link, logs = self.finish(drops=[5.0], fail_connects=10 ** 6, connect_seconds=0.0)
        self.assertTrue(texts(logs, "STILL BE ON"))
        self.assertLessEqual(runner.clock.now(), 60 + live.POWER_OFF_PATIENCE + 5)


class RebootMidSong(unittest.TestCase):
    def test_the_projector_rebooting_mid_song_gets_the_song_look_back(self):
        """A power cut mid-song: the reconnect puts the song's current look back as a complete look, then the song
        carries on in time."""
        start = -3 * 3600.0 + 60
        plan = StubPlan(seed=3, locks=[])
        runner, link, logs = night(start, start + 200, plan=plan, music_events=[play(start + 5)],
                                   drops=[start + 90], connect_seconds=3.0)
        back = texts(logs, "link up")[1][0]
        after = [s for s in runner.timeline if s.t >= back]
        first = after[0]
        self.assertTrue(first.source.startswith("song"))
        # a complete look (mode, colours and frame), not a change that assumes the projector kept the last one
        sent = [h for t, _, h in link.sent if t >= back][:len(show.standalone(first.cue))]   # (after the power command)
        self.assertEqual(sent, show.standalone(first.cue))
        # the first looks after the reconnect may wait for its power command's gap (never past the tolerance);
        # from a few seconds on, the song is exactly in time again
        self.assertLessEqual(max(abs(s.late) for s in after if s.source.startswith("song")), show.LATE_TOLERANCE_SECONDS)
        later = [s for s in after if s.source == "song" and s.t > back + 5]
        self.assertTrue(later)
        self.assertLess(max(abs(s.late) for s in later), 0.02)


class PanicOnABadLink(unittest.TestCase):
    def test_panic_holds_through_a_flapping_link(self):
        plan = StubPlan(hard=lambda: [blackout(900, "end")], locks=[])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (10, 10), "energy": (1, 3)})()
        drops = [float(t) for t in range(40, 300, 23)]
        runner, link, logs = night(0.0, 320, plan=plan, script=[(30.0, "!")], drops=drops, connect_seconds=1.0)
        after = [h for t, _, h in link.sent if t > 30]
        self.assertNotIn(POWER_ON, after)
        self.assertGreater(after.count(POWER_OFF), 1)                        # every reconnect sent it OFF again
        self.assertFalse([s for s in runner.timeline if s.t > 30])



class RestartMidCountdown(unittest.TestCase):
    def test_settings_put_back_inside_a_lock_wait_for_its_end(self):
        """A relaunch during the countdown: the operator's settings (refused inside a lock window) apply as soon as
        it is over, rather than being lost for the rest of the night."""
        clock = VirtualClock(-10.0)
        link = SimLink(clock, connect_seconds=0.0)
        logs: list[tuple[float, str]] = []
        plan = StubPlan(hard=countdown_like, locks=[LOCK])
        plan.phase_at = lambda t: None
        runner = LiveRunner(plan, clock, link, log=lambda m: logs.append((clock.now(), m)), end=40)
        runner.restore_settings(["lat 0.46"])
        asyncio.run(runner.run())
        said = texts(logs, "OPERATOR 'lat 0.46'")
        self.assertEqual(len(said), 1)
        self.assertGreaterEqual(said[0][0], LOCK[1])
        self.assertFalse(texts(logs, "refused: lock window"))

if __name__ == "__main__":
    unittest.main()
