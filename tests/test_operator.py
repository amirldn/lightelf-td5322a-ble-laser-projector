"""The operator controls typed while the night runs: set-list energy/focus/scenes, following Spotify and live audio
latency. Offline: fake laser, fake Spotify.

  .venv/bin/python -m unittest tests.test_operator -v
"""

from __future__ import annotations

import asyncio
import unittest

from lightelf import music
from lightelf.live import LiveRunner, SimLink, SoftContext, VirtualClock
from lightelf.spotify import FakePlayer
from shows import night
from shows.scenes import SCENES
from tests.stub_plan import StubPlan
from tests.test_music import LIB, play, song_sends

H = 3600.0


def soft_run(plan, t, n=40):
    out = []
    for _ in range(n):
        cue = plan.next_soft(t, SoftContext(3 * H, 0, []))
        if cue is not None:
            out.append(cue)
        t += cue.hold if cue is not None and cue.hold else 20
    return out


class PlanControlTests(unittest.TestCase):
    def test_an_energy_override_holds_the_set_list_at_that_level(self):
        plan = night.NightPlan()
        plan.set_signage(False)
        plan.set_energy(5)
        energies = [c.energy for c in soft_run(plan, night.clock("21:45")) if c.energy]   # 0 = a dark beat
        self.assertGreater(sum(e >= 4 for e in energies) / len(energies), 0.85, energies)
        plan.set_energy(None)
        calm = [c.energy for c in soft_run(plan, night.clock("22:08"), n=12) if c.energy]
        self.assertLess(max(calm), 5)

    def test_haze_focus_plays_only_beams_in_the_haze(self):
        plan = night.NightPlan()
        plan.set_focus("haze")
        t = night.clock("22:10")
        for cue in soft_run(plan, t, 60):
            key = cue.key
            if key.startswith("scene:"):
                self.assertEqual(SCENES[key.split(":")[1]].kind, "beam", cue.label)
            elif key != "blackout:beat" and not key.startswith(("frame:", "scene:logo")):
                item = next(i for i in plan.items if i.id == key)
                self.assertIn("haze", item.tags, cue.label)

    def test_a_focus_plays_no_signage(self):
        plan = night.NightPlan()
        plan.set_focus("shapes")
        t, _ = plan.signs[0]
        labels = [c.label for c in soft_run(plan, t - 60, 30)]
        self.assertFalse([l for l in labels if "signage" in l], labels)

    def test_bad_settings_are_refused(self):
        plan = night.NightPlan()
        with self.assertRaises(ValueError):
            plan.set_energy(6)
        with self.assertRaises(ValueError):
            plan.set_focus("lasers")
        with self.assertRaises(ValueError):
            plan.play_scene("no_such_scene", 0)

    def test_scenes_saved_for_midnight_need_forcing_before_it(self):
        plan = night.NightPlan()
        t = night.clock("22:00")
        with self.assertRaisesRegex(ValueError, "after midnight"):
            plan.play_scene("fireworks_show", t)
        plan.play_scene("fireworks_show", t, force=True)
        self.assertTrue(plan.queue)
        plan.play_scene("blade_storm", t)
        self.assertTrue(all("blade" in c.label for c in plan.queue if c.id != "blackout:beat"))


def runner_at(start, plan=None, layer=None, end=None):
    clock = VirtualClock(start)
    logs = []
    runner = LiveRunner(plan or StubPlan(seed=3), clock, SimLink(clock, connect_seconds=0.0),
                        log=lambda m: logs.append(m), end=end or start + 300, music=layer)
    return runner, clock, logs


class RunnerCommandTests(unittest.TestCase):
    def test_commands_log_what_happened(self):
        runner, _, logs = runner_at(night.clock("21:00"), night.NightPlan())

        async def go():
            replies = {}
            for line in ("e 4", "e 9", "f haze", "s fireworks_show", "s blade_storm", "sig off", "zz"):
                await runner._command(line)
                replies[line] = logs[-1].split("  ")[-1]
            return replies

        replies = asyncio.run(go())
        self.assertEqual(replies["e 4"], "ok")
        self.assertIn("refused", replies["e 9"])
        self.assertIn("after midnight", replies["s fireworks_show"])
        self.assertEqual(replies["s blade_storm"], "ok")
        self.assertTrue(replies["zz"].startswith(("unknown", "keys")))
        self.assertEqual(runner.plan.energy_override, 4)
        self.assertEqual(runner.plan.focus, "haze")
        self.assertFalse(runner.plan.signage)

    def test_the_stub_plan_refuses_set_list_controls(self):
        runner, _, logs = runner_at(-2 * H)
        asyncio.run(runner._command("e 3"))
        self.assertIn("no such control", logs[-1])

class MusicControlTests(unittest.TestCase):
    def layer(self, clock, events, latency=0.0):
        return music.MusicLayer(FakePlayer(clock, events), LIB.find, latency=latency, log=lambda m: None)

    def test_following_off_hands_the_wall_to_the_set_list_and_on_rejoins_in_time(self):
        start = -3 * H + 60
        clock = VirtualClock(start, script=[(start + 40, "music off"), (start + 70, "music on")])
        layer = self.layer(clock, [play(start + 10)])
        runner = LiveRunner(StubPlan(seed=3), clock, SimLink(clock, connect_seconds=0.0), log=lambda m: None,
                            end=start + 110, music=layer)
        asyncio.run(runner.run())
        between = [s for s in runner.timeline if start + 40.5 < s.t < start + 69.5]   # a cue on the wire finishes
        self.assertTrue(between)
        self.assertFalse([s for s in between if s.source.startswith("song")])
        self.assertTrue([s for s in between if s.source == "soft"])
        after = [s for s in song_sends(runner) if s.t > start + 71]
        self.assertTrue(after)
        for s in after:                         # back on the beat, nothing dragged in late
            self.assertAlmostEqual(s.t, start + 10 + s.cue.at, delta=0.05)
        self.assertFalse([s for s in runner.timeline if "skipped" in s.source])

    def test_a_latency_nudge_moves_the_next_cues_at_once(self):
        start = -3 * H + 60
        clock = VirtualClock(start, script=[(start + 40, "lat 0.3")])
        layer = self.layer(clock, [play(start + 10)])
        runner = LiveRunner(StubPlan(seed=3), clock, SimLink(clock, connect_seconds=0.0), log=lambda m: None,
                            end=start + 90, music=layer)
        asyncio.run(runner.run())
        self.assertAlmostEqual(layer.latency, 0.3)
        for s in song_sends(runner):
            expected = start + 10 + s.cue.at + (0.3 if s.t > start + 40.5 else 0.0)
            self.assertAlmostEqual(s.t, expected, delta=0.05, msg=s.cue.label)


if __name__ == "__main__":
    unittest.main()
