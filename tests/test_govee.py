"""Govee room lights: packets, off/on bookkeeping (fake lights, no Bluetooth) and the night's switch."""
import asyncio
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lightelf import govee, live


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
