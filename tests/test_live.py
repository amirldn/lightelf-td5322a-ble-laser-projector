"""Offline tests for the show engine and the all-night live runner. No Bluetooth.

  .venv/bin/python -m unittest discover -s tests -v
"""

from __future__ import annotations

import asyncio
import unittest

from lightelf import art, live, show
from lightelf.client import COMMAND_GAP_SECONDS
from lightelf.live import LiveRunner, SimLink, VirtualClock
from lightelf.protocol import power_command
from lightelf.show import blackout, builtin, frame
from tests.stub_plan import StubPlan

POWER_OFF = power_command(False, cmd_new_type=False)


def digit(n: int, at: float):
    return frame(at, f"digit {n}", art.to_points(art.text(str(n), height=250), 7, steps=2, budget=45), hold=1)


def countdown_like():
    """Stub countdown: digits 10..1 on the second, a built-in at 0 (independent of the real show's times)."""
    return [digit(n, -float(n)) for n in range(10, 0, -1)] + [builtin(0, "zero", "line", 48, hold=30)]


def simulate(plan, start, *, end=None, script=(), jumps=(), drops=(), connect_seconds=0.0, fail_connects=0):
    clock = VirtualClock(start, script=script, jumps=jumps)
    link = SimLink(clock, connect_seconds=connect_seconds, drops=drops, fail_connects=fail_connects)
    logs: list[tuple[float, str]] = []
    runner = LiveRunner(plan, clock, link, log=lambda m: logs.append((clock.now(), m)), end=end)
    asyncio.run(runner.run())
    return runner, link, logs


def texts(logs, needle):
    return [(t, m) for t, m in logs if needle in m]


class EngineTests(unittest.TestCase):
    def test_party_projector_stays_off_until_opening_even_after_panic_resume(self):
        from lightelf.protocol import power_command
        from shows import night

        start = night.LASER_START
        runner, link, _ = simulate(night.NightPlan(), start - 30, end=start + 155,
                                   script=[(start - 20, "!"), (start - 10, "r")])
        power_on = power_command(True, cmd_new_type=False)
        power_off = power_command(False, cmd_new_type=False)
        self.assertEqual(link.sent[0][2], power_off)
        self.assertEqual([t for t, _, cmd in link.sent if cmd == power_on], [start])
        self.assertTrue(all(cmd == power_off for t, _, cmd in link.sent if t < start))
        opening = [s for s in runner.timeline if s.source == "hard"]
        self.assertEqual([s.cue.label for s in opening], [c.label for c in night.opening(night.HAZE)])
        self.assertEqual(opening[0].cue.label, "EPILEPSY WARNING")
        self.assertTrue(all(abs(s.late) < 0.02 for s in opening))

    def test_welcome_cards_have_time_to_read_and_the_parrot_is_optional(self):
        from unittest.mock import patch
        from shows import night, settings

        for haze, guest in ((True, "GUEST"), (False, "")):
            with self.subTest(haze=haze), patch.object(settings, "NYE_PARROT_GUEST", guest):
                opening = show.build(night.opening(haze), assume_builtin_before=True)
                labels = [c.label for c in opening]
                self.assertLess(labels.index("Welcome: YOU HAVE FOUND YOURSELF"), labels.index("Welcome: A-Knot reveal"))
                self.assertLess(labels.index("Welcome: A-Knot reveal"), labels.index("Welcome: < THAT WAS MY LOGO"))
                self.assertEqual("Welcome: " + settings.NYE_PARROT_MESSAGE[1] in labels, bool(guest))
                for cue, after in zip(opening, opening[1:]):
                    if cue.kind == show.FRAME and cue.label.startswith("Welcome:"):
                        self.assertGreaterEqual(after.send_start - cue.at, 4.5, cue.label)

    def test_cue_identity_semantics(self):
        a, b = blackout(0, "x"), blackout(0, "x")
        self.assertNotEqual(a, b)
        self.assertEqual([a, b].index(b), 1)

    def test_fits_before(self):
        hard = show.build([frame(100, "hard", art.to_points(art.spark(), 1, steps=4))])[0]
        soft = show.encode(builtin(0, "soft", "line", 25))
        room = hard.send_start - COMMAND_GAP_SECONDS - show.SOFT_MARGIN_SECONDS - soft.seconds
        self.assertTrue(show.fits_before(soft, room - 0.01, hard))
        self.assertFalse(show.fits_before(soft, room + 0.01, hard))
        self.assertTrue(show.fits_before(soft, 1e9, None))

    def test_build_refuses_overlap(self):
        with self.assertRaisesRegex(show.ShowError, "overlaps"):
            show.build([builtin(-1.0, "burst", "line", 19), digit(1, -0.6)])

    def test_play_catch_up_is_index_based(self):
        """Identical-looking cues must not confuse catch-up (the old `in` test used dataclass ==)."""
        cues = show.build([blackout(t, "same") for t in (-20, -10, 0)])

        class Fake:
            sent = []

            async def send(self, hex_command):
                self.sent.append(hex_command)

        class FrozenClock:  # T-5 forever: the -20 and -10 cues are past, -10 gets re-sent
            def now(self):
                return -5.0

            async def sleep_until(self, t):
                return None

        clock = FrozenClock()
        fake = Fake()
        logs = []
        asyncio.run(show.play(fake, cues, clock, log=logs.append))
        self.assertIn("catch-up: re-sending 'same'", logs[0])
        self.assertEqual(len(fake.sent), 2)  # catch-up + the T+0 cue

    def test_real_countdown_builds_as_hard_cues(self):
        from shows import nye_countdown
        cues = show.build(nye_countdown.cues(), assume_builtin_before=True)
        self.assertTrue(all(len(c.points) <= 160 for c in cues if c.points is not None))


class LiveRunnerTests(unittest.TestCase):
    def _yield_scenario(self):
        hard_frame = lambda: [frame(100, "HARD", art.to_points(art.spark(radius=230), 1, steps=4), hold=20)]
        plan = StubPlan(hard=hard_frame, locks=[], big_frames=True)
        plan.phase_at = lambda t: type("P", (), {"name": "test", "hold": (33, 33), "energy": (1, 5)})()
        # The first soft frame lands at ~0.97 s; a 97.03 s hold makes the next one due at ~98.0 s.
        # The hard cue must start sending at ~99.36 s, so 98.0 + 0.64 s + gap + margin (1.44 s) does not fit in the 1.36 s left.
        plan.rng.uniform = lambda a, b: 97.03
        runner, link, logs = simulate(plan, 0.0, end=140)
        hard = next(s for s in runner.timeline if s.source == "hard")
        self.assertAlmostEqual(hard.late, 0.0, delta=0.01)
        # No command (other than the hard cue's own) may be on the air within the gap before it.
        hard_hex = hard.cue.commands[-1]
        for start, end, hex_command in link.sent:
            if hex_command != hard_hex:
                self.assertFalse(hard.cue.send_start - COMMAND_GAP_SECONDS < end <= hard.cue.at,
                                 f"command ending at {end:.2f} crowds the hard cue")
        self.assertFalse([s for s in runner.timeline if s.source == "soft" and 97.5 < s.t < 100])
        # Soft fill resumes after the hard cue's hold.
        self.assertTrue(any(s.source == "soft" and s.t > 100 for s in runner.timeline))
        return plan, logs

    def test_soft_cue_yields_to_hard_cue(self):
        """Normal path: too little room for any cue, so the plan isn't even asked (no cue wasted)."""
        plan, logs = self._yield_scenario()
        self.assertFalse(texts(logs, "yields to the next hard cue"))

    def test_soft_cue_yields_to_hard_cue_safety_net(self):
        """If the plan IS asked and its cue doesn't fit, the cue is dropped, never sent late or early."""
        saved = live.MAX_CUE_SECONDS
        live.MAX_CUE_SECONDS = 0.0
        try:
            plan, logs = self._yield_scenario()
        finally:
            live.MAX_CUE_SECONDS = saved
        self.assertTrue(texts(logs, "yields to the next hard cue"))

    def test_override_refused_inside_lock_window_but_panic_and_resume_work(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)])
        plan.phase_at = lambda t: None  # no soft fill: just the countdown
        script = [(-8.7, "b"), (-8.6, "m HELLO"), (-8.5, "n"), (-8.4, "h"), (-6.5, "!"), (-3.7, "r")]
        runner, link, logs = simulate(plan, -20.0, end=10, script=script)
        self.assertEqual(len(texts(logs, "refused: lock window")), 4)
        self.assertFalse([s for s in runner.timeline if s.source == "override"])
        self.assertEqual(plan.injected, [])
        self.assertIn(POWER_OFF, [h for _, _, h in link.sent])
        self.assertTrue(texts(logs, "suppressed (panic is on"))
        zero = next(s for s in runner.timeline if s.cue.label == "zero")
        self.assertAlmostEqual(zero.late, 0.0, delta=0.01)

    def test_resync_jump_warns_and_never_resyncs_inside_lock(self):
        plan = StubPlan(hard=lambda: [blackout(1000, "end")], locks=[(200.0, 260.0)])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (20, 20), "energy": (1, 5)})()
        runner, link, logs = simulate(plan, 0.0, end=1000, jumps=[(100.0, 2.0), (210.0, 3.0)])
        warnings = texts(logs, "WARNING: clock jumped")
        self.assertEqual(len(warnings), 2)
        self.assertIn("+2.00s", warnings[0][1])
        self.assertIn("+3.00s", warnings[1][1])
        self.assertGreaterEqual(warnings[1][0], 260.0)  # applied only after the lock window
        self.assertFalse([s for s in runner.timeline if s.source == "soft" and 200 <= s.t < 260])

    def test_midnight_star_lands_in_time_to_appear_on_the_kick(self):
        from shows import night

        runner, link, _ = simulate(night.NightPlan(), -4, end=2)
        final = [c for c in runner.hard if -1.5 <= c.at <= 0]
        sends = [(a, b, cmd) for a, b, cmd in link.sent if -1.9 < a < 0]
        self.assertEqual([cmd for _, _, cmd in sends], [c.commands[0] for c in final])
        self.assertEqual([round(b, 3) for _, b, _ in sends], [-1.45, -.84, -.2])
        self.assertTrue(all(b[0] - a[1] >= .3 - 1e-6 for a, b in zip(sends, sends[1:])))

    def test_first_list_on_each_connection_brings_the_mode_switch(self):
        from lightelf.program import Scene, enter_command

        def hard():
            lists = [show.program(at, f"list {at}", [Scene("lines", 39, 2.0)]) for at in (10, 20, 40, 50)]
            for cue in lists:
                cue.commands = cue.commands[:1]
            return [show.frame(5, "drawing", [[0, 0, 0, 0], [100, 0, 7, 0]]), *lists, blackout(60, "end")]

        plan = StubPlan(hard=hard, locks=[(0.0, 60.0)])
        plan.phase_at = lambda t: None
        runner, link, _ = simulate(plan, 0.0, end=62, drops=[30.0], connect_seconds=2.0)
        self.assertEqual(link.opens, 2)
        switches = [b for _, b, cmd in link.sent if cmd == enter_command()]
        self.assertEqual(len(switches), 2)
        self.assertTrue(10 < switches[0] < 11 and 40 < switches[1] < 44, switches)    # the drop shows at the next send
        self.assertTrue(all(abs(s.late) < .01 for s in runner.timeline if s.source == "hard"))

    def test_the_switch_never_delays_the_next_cue(self):
        """A reconnect just before midnight: the white star has no room for the switch, and the kick stays on time."""
        from lightelf.program import enter_command
        from shows import night

        runner, link, _ = simulate(night.NightPlan(), -4, end=2)
        late = {s.cue.label: s.late for s in runner.timeline}
        self.assertLess(abs(next(v for k, v in late.items() if k.startswith("MIDNIGHT"))), .01)
        self.assertFalse([b for _, b, cmd in link.sent if cmd == enter_command() and -1.5 < b < 0])

    def test_link_drop_at_t_minus_10_still_lands_midnight(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, -20.0, end=10, drops=[-10.0], connect_seconds=3.0)
        self.assertTrue(texts(logs, "link problem"))
        self.assertEqual(link.opens, 2)
        landed = {s.cue.label: s for s in runner.timeline}
        self.assertNotIn("digit 9", landed)                 # lost during the outage
        self.assertIn("digit 3", landed)
        self.assertAlmostEqual(landed["zero"].late, 0.0, delta=0.01)
        for s in runner.timeline:
            self.assertLessEqual(abs(s.late), show.LATE_TOLERANCE_SECONDS)

    def test_reconnect_retries_and_shouts(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, -60.0, end=10, fail_connects=6, connect_seconds=1.0)
        self.assertTrue(texts(logs, "LINK DOWN 5x"))
        self.assertAlmostEqual(next(s for s in runner.timeline if s.cue.label == "zero").late, 0.0, delta=0.01)

    def test_plan_errors_rest_the_fill_but_hard_still_runs(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)], soft_error=RuntimeError("bug"))
        runner, link, logs = simulate(plan, -800.0, end=10)
        self.assertTrue(texts(logs, "PLAN FAILED 5x"))
        failed_at = texts(logs, "PLAN FAILED 5x")[0][0]
        retried = [t for t, m in texts(logs, "plan error (1x)") if t > failed_at]   # it tried again after resting
        self.assertTrue(retried and retried[0] >= failed_at + live.PLAN_REST - 1)
        self.assertAlmostEqual(next(s for s in runner.timeline if s.cue.label == "zero").late, 0.0, delta=0.01)

    def test_operator_keys_outside_lock(self):
        plan = StubPlan(hard=lambda: [blackout(600, "end")], locks=[])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (60, 60), "energy": (1, 3)})()
        script = [(10, "b"), (40, "m happy birthday"), (80, "p"), (200, "r"), (230, "x")]
        runner, link, logs = simulate(plan, 0.0, end=400, script=script)
        self.assertEqual(plan.injected[0][0], "go_big")
        self.assertTrue(any(s.cue.label.startswith("go big") for s in runner.timeline))
        self.assertTrue(any(s.source == "override" and "HAPPY BIRTHDAY" in s.cue.label.upper() for s in runner.timeline))
        self.assertFalse([s for s in runner.timeline if s.source == "soft" and 80 < s.t < 200])  # paused
        self.assertTrue([s for s in runner.timeline if s.source == "soft" and s.t >= 200])
        self.assertTrue(texts(logs, "unknown"))

    def test_mid_countdown_start_catches_up(self):
        """Starting (or reconnecting) inside a lock window re-sends the look that should be up now."""
        cues = lambda: [frame(-30, "A", digit(1, 0).points, hold=60), frame(-10, "B", digit(2, 0).points, hold=60)]
        plan = StubPlan(hard=cues, locks=[(-35.0, 10.0)])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, -25.0, end=5, connect_seconds=0.5)
        self.assertEqual([(s.source, s.cue.label) for s in runner.timeline], [("catch-up", "A"), ("hard", "B")])

    def test_panic_survives_a_reconnect(self):
        """A link drop after panic must not switch the laser back on: the reconnect sends power OFF."""
        plan = StubPlan(hard=lambda: [blackout(600, "end")], locks=[])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (30, 30), "energy": (1, 3)})()
        runner, link, logs = simulate(plan, 0.0, end=300, script=[(20, "!"), (60, "m HELLO")], drops=[45.0])
        self.assertEqual(link.opens, 2)
        after = [h for t, _, h in link.sent if t > 20]
        self.assertNotIn(power_command(True, cmd_new_type=False), after)
        self.assertIn(POWER_OFF, [h for t, _, h in link.sent if t > 45])   # the reconnect's power command was OFF
        self.assertTrue(texts(logs, "kept OFF: panic is on"))
        self.assertTrue(texts(logs, "REFUSED, panic is on"))       # no message frames while panicked
        self.assertFalse([s for s in runner.timeline if s.t > 20])

    def test_panic_with_the_link_down_says_so(self):
        plan = StubPlan(hard=lambda: [blackout(600, "end")], locks=[])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, 0.0, end=100, script=[(20, "!")], drops=[10.0], connect_seconds=1.0)
        self.assertTrue(texts(logs, "PANIC NOT DELIVERED"))
        self.assertTrue(texts(logs, "kept OFF"))
        self.assertEqual([h for t, _, h in link.sent if t > 20][:1], [POWER_OFF])
        self.assertNotIn(power_command(True, cmd_new_type=False), [h for t, _, h in link.sent if t > 20])

    def test_a_bug_in_a_command_or_a_look_never_ends_the_night(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)])
        plan.phase_at = lambda t: type("P", (), {"name": "p", "hold": (20, 20), "energy": (1, 3)})()
        def broken(*a, **k):
            raise TypeError("a bug")
        plan.set_energy = broken
        runner, link, logs = simulate(plan, -120.0, end=10, script=[(-100, "e 4")])
        self.assertTrue(texts(logs, "failed: TypeError"))
        self.assertAlmostEqual(next(s for s in runner.timeline if s.cue.label == "zero").late, 0.0, delta=0.01)

    def test_after_a_reconnect_the_look_is_put_back(self):
        """The projector may have rebooted into its own mode: the current hard look is re-sent even though it landed."""
        cues = lambda: [frame(10, "A", digit(1, 0).points, hold=200), blackout(600, "end")]
        plan = StubPlan(hard=cues, locks=[])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, 0.0, end=300, drops=[60.0], connect_seconds=2.0)
        self.assertEqual([(s.source, s.cue.label) for s in runner.timeline], [("hard", "A"), ("catch-up", "A")])

    def test_the_night_ends_with_the_laser_off(self):
        plan = StubPlan(hard=lambda: [blackout(100, "end")], locks=[])
        plan.phase_at = lambda t: None
        runner, link, logs = simulate(plan, 0.0, end=160)
        self.assertEqual(link.sent[-1][2], POWER_OFF)
        self.assertTrue(texts(logs, "laser powered off"))

    def test_govee_by_hand_is_refused_just_before_the_countdown(self):
        plan = StubPlan(hard=countdown_like, locks=[(-15.0, 30.0)])
        plan.phase_at = lambda t: None
        clock = VirtualClock(-400.0, script=[(-390.0, "govee off"), (-200.0, "govee off"), (-190.0, "govee status")])
        logs = []
        calls = []
        govee = type("G", (), {"command": lambda self, a: calls.append(a)})()
        runner = LiveRunner(plan, clock, SimLink(clock, connect_seconds=0.0), log=lambda m: logs.append(m), end=10,
                            govee=govee)
        asyncio.run(runner.run())
        self.assertEqual(calls, ["off", "status"])
        self.assertEqual(len([m for m in logs if "countdown is too close" in m]), 1)

    def test_whole_night_with_real_countdown(self):
        """18:00 -> 05:00 on the stub plan: deterministic, every hard cue on time, nothing soft in locks."""
        def run():
            return simulate(StubPlan(seed=7), -6 * 3600.0 - 5)

        runner, link, logs = run()
        again, _, _ = run()
        self.assertEqual([(round(s.t, 3), s.cue.key) for s in runner.timeline],
                         [(round(s.t, 3), s.cue.key) for s in again.timeline])
        hard = [s for s in runner.timeline if s.source == "hard"]
        self.assertEqual(len(hard), len(runner.hard))
        self.assertLess(max(abs(s.late) for s in hard), 0.01)
        (lock_start, lock_end), = runner.locks
        self.assertFalse([s for s in runner.timeline if s.source == "soft" and lock_start <= s.t - s.cue.seconds < lock_end])
        self.assertGreater(len([s for s in runner.timeline if s.source == "soft"]), 300)


if __name__ == "__main__":
    unittest.main()
