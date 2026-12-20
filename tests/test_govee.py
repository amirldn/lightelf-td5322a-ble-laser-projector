"""Govee room lights: packets, off/on bookkeeping (fake lights, no Bluetooth) and the night's switch."""
import asyncio
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lightelf import govee, live


class NightLightSettings(unittest.TestCase):
    def test_app_control_never_creates_a_switch_or_schedule(self):
        from tools import night

        with mock.patch.object(night.settings, "GOVEE_LIGHTS", {"A": "test"}, create=True), \
                mock.patch.object(govee, "GoveeSwitch") as switch:
            for auto, flag in ((False, None), (False, "off"), (True, "off")):
                runner = mock.Mock(govee=None, locks=[(-615, 263)])
                with mock.patch.object(night.settings, "GOVEE_AUTO", auto):
                    night.start_govee(mock.Mock(govee=flag), runner, real=True)
                self.assertIsNone(runner.govee)
            switch.assert_not_called()

    def test_explicit_on_can_override_app_control(self):
        from tools import night

        runner = mock.Mock(govee=None, locks=[])
        with mock.patch.object(night.settings, "GOVEE_LIGHTS", {"A": "test"}, create=True), \
                mock.patch.object(night.settings, "GOVEE_AUTO", False), \
                mock.patch.object(govee, "GoveeSwitch") as switch:
            night.start_govee(mock.Mock(govee="on"), runner, real=True)
        switch.assert_called_once_with(runner.log, count=1, dry=False)


class FakeLight:
    """Stands in for govee.Light: a dict of name -> power, recording the order lights were switched."""
    world: dict[str, int] = {}
    order: list[str] = []

    def __init__(self, device, name):
        self.name = name

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc):
        pass

    async def read(self):
        return govee.Reading(power=self.world[self.name], brightness=25, mode="0dffbfcc0a8c")

    async def set_power(self, on):
        self.world[self.name] = 1 if on else 0
        self.order.append(f"{self.name} {'on' if on else 'off'}")
        return True


LIGHTS = {"BOX": "Music box", "A": "Lamp A", "B": "Lamp B", "C": "Lamp C"}


class OffOn(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        FakeLight.world = {"BOX": 1, "A": 1, "B": 1, "C": 0}
        FakeLight.order = []
        self.lines = []

        async def locate(names):
            return {n: object() for n in names}
        for patch in (mock.patch.object(govee, "STATE_FILE", Path(tmp.name) / "state.json"),
                      mock.patch.object(govee, "Light", FakeLight),
                      mock.patch.object(govee, "locate", locate),
                      mock.patch.object(govee, "BOX_RELEASE_SECONDS", 0)):
            patch.start()
            self.addCleanup(patch.stop)

    def run_(self, coro):
        return asyncio.run(coro)

    def test_packet_checksum(self):
        p = govee.packet(0x33, 0x01, 0x00)
        self.assertEqual(len(p), 20)
        self.assertEqual(p.hex(), "3301" + "00" * 17 + "32")
        self.assertEqual(govee.packet(0xAA, 0x01)[-1], 0xAA ^ 0x01)

    def test_box_off_first_and_on_last(self):
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.order[0], "BOX off")
        FakeLight.order.clear()
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.order[-1], "BOX on")

    def test_on_wakes_only_what_was_lit(self):
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(set(FakeLight.world.values()), {0})
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.world, {"BOX": 1, "A": 1, "B": 1, "C": 0})
        self.assertTrue(any("left off" in line and "Lamp C" in line for line in self.lines))

    def test_off_twice_keeps_the_first_record(self):
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))   # everything reads off now
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.world, {"BOX": 1, "A": 1, "B": 1, "C": 0})

    def test_an_old_unanswered_off_is_forgotten(self):
        """An "off" hours ago with no "on" after it (the lights since switched off by hand) mustn't make the
        countdown's "on" wake lights that were off when it ran."""
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        state = govee._load_state()
        govee._save_state({**state, "at": state["at"] - govee.MERGE_WITHIN_SECONDS - 1})
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))   # everything reads off now
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(set(FakeLight.world.values()), {0})

    def test_off_after_an_on_takes_a_fresh_record(self):
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        FakeLight.world["A"] = 0                                        # someone switched A off in the app
        self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.world["A"], 0)

    def test_box_lights_go_off_with_the_box_and_come_back(self):
        """Switching the box off takes its lights with it: they read off, but they were on, so "on" wakes them."""
        class Boxed(FakeLight):
            async def set_power(self, on):
                ok = await super().set_power(on)
                if self.name == "BOX" and not on:
                    self.world["A"] = 0
                return ok
        with mock.patch.object(govee, "Light", Boxed):
            self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append, box_lights=("A",)))
            self.assertIn("Lamp A: off (went off with the music box)", self.lines)
            self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.world, {"BOX": 1, "A": 1, "B": 1, "C": 0})

    def test_a_light_that_fails_is_reported(self):
        class Flaky(FakeLight):
            async def set_power(self, on):
                if self.name == "B":
                    raise TimeoutError("no answer")
                return await super().set_power(on)
        with mock.patch.object(govee, "Light", Flaky):
            self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.assertIn("not reached: Lamp B", self.lines[-1])


    def test_a_link_drop_right_after_switching_off_still_records_the_light_was_on(self):
        """The off went through, the confirmation didn't: the retry reads the light off. It was on before, so "on"
        must wake it (and the box's own lights with the box)."""
        dropped = set()

        class Drops(FakeLight):
            async def set_power(self, on):
                ok = await super().set_power(on)
                if self.name == "BOX" and not on:
                    self.world["A"] = 0
                if not on and self.name in ("BOX", "B") and self.name not in dropped:
                    dropped.add(self.name)
                    raise ConnectionError("link lost")
                return ok
        with mock.patch.object(govee, "Light", Drops):
            self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append, box_lights=("A",)))
            self.run_(govee.switch_on(LIGHTS, "BOX", self.lines.append))
        self.assertEqual(FakeLight.world, {"BOX": 1, "A": 1, "B": 1, "C": 0})

    def test_a_light_that_hangs_is_given_up_on(self):
        class Hangs(FakeLight):
            async def __aenter__(self):
                if self.name == "B":
                    await asyncio.sleep(3600)
                return self
        with mock.patch.object(govee, "Light", Hangs), mock.patch.object(govee, "LIGHT_TIMEOUT", 0.05):
            self.run_(govee.switch_off(LIGHTS, "BOX", self.lines.append))
        self.assertIn("not reached: Lamp B", self.lines[-1])
        self.assertEqual(FakeLight.world["A"], 0)

class NightSwitch(unittest.TestCase):
    def test_runner_command_and_status(self):
        lines = []

        async def go():
            switch = govee.GoveeSwitch(lines.append, count=18, dry=True)
            switch.command("off")
            self.assertTrue(switch.busy)
            switch.command("on")                       # refused: still switching off
            await switch._task
            self.assertEqual(switch.status()["state"], "off")
            switch.command("sideways")
            return switch
        asyncio.run(go())
        self.assertTrue(any("refused" in line for line in lines))
        self.assertTrue(any("simulated: 18 lights off" in line for line in lines))
        self.assertTrue(any("govee off | govee on" in line for line in lines))

    def test_countdown_schedule(self):
        lines = []
        clock = live.VirtualClock(-615.0 - govee.OFF_BEFORE_LOCK - 60, speed=None)

        async def go():
            switch = govee.GoveeSwitch(lines.append, count=3, dry=True)
            switch.around((-615.0, 352.0))
            self.assertEqual((switch.off_at, switch.on_at), (-615.0 - govee.OFF_BEFORE_LOCK, 352.0 + govee.ON_AFTER_LOCK))
            task = asyncio.create_task(switch.schedule(clock))
            await asyncio.sleep(0.6)
            self.assertEqual(switch.state, "idle")      # not time yet
            clock.t = switch.off_at
            await asyncio.sleep(0.6)
            self.assertEqual(switch.state, "switching off")
            await switch._task
            clock.t = switch.on_at + 1
            await asyncio.sleep(0.6)
            await switch._task
            await task
            return switch.state
        self.assertEqual(asyncio.run(go()), "on")


if __name__ == "__main__":
    unittest.main()


class ChildProcess(unittest.TestCase):
    """The night's switch runs tools.govee as a child process; here a stand-in script plays the child."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.count = self.dir / "runs"
        patch = mock.patch.object(govee, "STATE_FILE", self.dir / "state.json")
        patch.start()
        self.addCleanup(patch.stop)

    def child(self, body: str) -> str:
        script = self.dir / "child.sh"
        script.write_text(f"#!/bin/sh\necho \"$4\" >> {self.count}\n{body}\n")
        script.chmod(0o755)
        return str(script)

    def runs(self):
        return self.count.read_text().split() if self.count.exists() else []

    def test_a_run_that_hangs_is_stopped(self):
        lines = []

        async def go():
            switch = govee.GoveeSwitch(lines.append, count=3, python=self.child("exec sleep 30"))
            switch.run_timeout = 0.3
            switch.command("off")
            await switch._task
            return switch
        switch = asyncio.run(go())
        self.assertEqual(switch.state, "failed")
        self.assertIn("stopped", switch.detail)
        self.assertFalse(switch.busy)

    def test_the_countdowns_on_is_tried_once_more_when_lights_were_missed(self):
        lines = []
        clock = live.VirtualClock(0.0, speed=None)

        async def go():
            switch = govee.GoveeSwitch(lines.append, count=3,
                                       python=self.child('echo "done: on 2 of 3; not reached: Lamp B"'))
            switch.off_at, switch.on_at = -100.0, 1.0
            task = asyncio.create_task(switch.schedule(clock))
            await asyncio.sleep(0.1)
            clock.t = 2.0
            await task
            await asyncio.wait_for(switch._task, 10)     # the second run (it is started, not awaited)
        with mock.patch.object(govee, "ON_RETRY_AFTER", 0.1):
            asyncio.run(go())
        self.assertEqual(self.runs(), ["on", "on"])
        self.assertTrue([m for m in lines if "trying once more" in m])

    def test_a_restart_after_on_time_switches_the_lights_on(self):
        """Restarted (a crash, Apply changes) after the countdown's "on" time with the lights still off: on now."""
        govee._save_state({"at": __import__("time").time() - 600, "resumed": False, "lights": {"A": {"power": 1}}})
        lines = []
        clock = live.VirtualClock(500.0, speed=None)

        async def go():
            switch = govee.GoveeSwitch(lines.append, count=1, python=self.child('echo "done: on 1 of 1"'))
            switch.off_at, switch.on_at = -900.0, 380.0
            await switch.schedule(clock)
            await switch._task
        asyncio.run(go())
        self.assertEqual(self.runs(), ["on"])

    def test_a_run_cut_short_by_the_night_stopping_takes_its_child_with_it(self):
        """The night crashing (or being stopped) mid-run: the child is killed, so a relaunch never has two runs
        talking to the lights at once."""
        import os
        pid_file = self.dir / "pid"

        async def go():
            switch = govee.GoveeSwitch(lambda m: None, count=3, python=self.child(f"echo $$ > {pid_file}; exec sleep 30"))
            switch.command("off")
            while not pid_file.exists() or not pid_file.read_text().strip():
                await asyncio.sleep(0.02)
            switch._task.cancel()
            await asyncio.sleep(0.3)
        asyncio.run(go())
        pid = int(pid_file.read_text())
        alive = os.popen(f"ps -o stat= -p {pid}").read().strip()
        self.assertIn(alive, ("", "Z"), f"child {pid} still running ({alive})")
