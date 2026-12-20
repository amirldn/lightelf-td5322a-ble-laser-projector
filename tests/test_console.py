"""The phone console and the operator controls behind it: set-list energy/focus/scenes, following Spotify, live audio
latency, command replies, the status snapshot, and the HTTP server's key. Offline: fake laser, fake Spotify.

  .venv/bin/python -m unittest tests.test_console -v
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import json
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path
from unittest import mock

from lightelf import live, music
from lightelf.live import LiveRunner, SimLink, SoftContext, VirtualClock
from lightelf.spotify import FakePlayer
from shows import night
from shows.scenes import SCENES
from tests.stub_plan import StubPlan
from tests.test_music import LIB, RUN, play, song_sends
from tools import console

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
    def test_commands_reply_with_what_happened(self):
        runner, clock, _ = runner_at(night.clock("21:00"), night.NightPlan())

        async def go():
            replies = {}
            for line in ("e 4", "e 9", "f haze", "s fireworks_show", "s blade_storm", "sig off", "zz"):
                future = concurrent.futures.Future()
                await runner._command((line, future))
                replies[line] = future.result()
            return replies

        replies = asyncio.run(go())
        self.assertEqual(replies["e 4"], ["ok"])
        self.assertIn("refused", replies["e 9"][0])
        self.assertIn("after midnight", replies["s fireworks_show"][0])
        self.assertEqual(replies["s blade_storm"], ["ok"])
        self.assertTrue(replies["zz"][0].startswith("unknown"))
        self.assertEqual(runner.plan.controls()["energy"], 4)
        self.assertEqual(runner.plan.controls()["focus"], "haze")
        self.assertFalse(runner.plan.controls()["signage"])

    def test_the_stub_plan_refuses_set_list_controls(self):
        runner, _, logs = runner_at(-2 * H)
        asyncio.run(runner._command("e 3"))
        self.assertIn("no such control", logs[-1])

    def test_status_is_plain_data(self):
        runner, clock, _ = runner_at(night.clock("22:10"), night.NightPlan(), end=night.clock("22:12"))
        asyncio.run(runner.run())
        st = runner.status()
        json.dumps(st)
        self.assertEqual(st["phase"], "into_the_wild")
        self.assertTrue(st["now"]["label"])
        self.assertEqual(st["controls"]["energy"], None)
        self.assertIsNone(st["music"])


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

    def test_status_reports_the_song_and_its_sync(self):
        start = -3 * H + 60
        clock = VirtualClock(start)
        layer = self.layer(clock, [play(start + 5)])
        runner = LiveRunner(StubPlan(seed=3), clock, SimLink(clock, connect_seconds=0.0), log=lambda m: None,
                            end=start + 60, music=layer)
        asyncio.run(runner.run())
        m = runner.status()["music"]
        self.assertEqual(m["track"]["title"], "Run")
        self.assertEqual(m["show"]["title"], RUN.TITLE)
        self.assertAlmostEqual(m["show"]["position"], 55, delta=1)
        self.assertIn("bar", m["show"]["where"])
        self.assertLess(abs(m["show"]["sync"]["worst"]), 0.05)


class ServerTests(unittest.TestCase):
    """The HTTP side, against a runner on its own event loop (as in the night)."""

    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        tmp = Path(cls.tmp.name)
        cls.patch = mock.patch.multiple(console, LOG_DIR=tmp, TOKEN_FILE=tmp / "token", INFO_FILE=tmp / "info.json")
        cls.patch.start()
        cls.loop = asyncio.new_event_loop()
        threading.Thread(target=cls.loop.run_forever, daemon=True).start()
        start = night.clock("21:00")
        clock = VirtualClock(start, speed=50)
        cls.runner = LiveRunner(night.NightPlan(), clock, SimLink(clock, connect_seconds=0.0), log=lambda m: None,
                                end=start + 3 * H)
        cls.task = asyncio.run_coroutine_threadsafe(cls.runner.run(), cls.loop)
        cls.console = console.Console(cls.runner, cls.loop, port=0, log=lambda m: None)
        with mock.patch.object(console.Console, "_check_claude", lambda self: None):
            assert cls.console.start()
        cls.base = f"http://127.0.0.1:{cls.console.port}"

    @classmethod
    def tearDownClass(cls):
        cls.console.server.shutdown()
        async def stop():
            for task in asyncio.all_tasks():
                if task is not asyncio.current_task():
                    task.cancel()
            await asyncio.sleep(0.05)
        asyncio.run_coroutine_threadsafe(stop(), cls.loop).result(5)
        cls.loop.call_soon_threadsafe(cls.loop.stop)
        cls.patch.stop()
        cls.tmp.cleanup()

    def get(self, path, key=True, cookie=None):
        headers = {"X-Laser-Key": self.console.token} if key else {}
        if cookie:
            headers["Cookie"] = cookie
        return urllib.request.urlopen(urllib.request.Request(self.base + path, headers=headers), timeout=10)

    def post(self, path, body):
        req = urllib.request.Request(self.base + path, data=json.dumps(body).encode(), method="POST",
                                     headers={"X-Laser-Key": self.console.token, "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.loads(r.read())

    def test_without_the_key_there_is_nothing(self):
        for path in ("/", "/api/status"):
            with self.assertRaises(urllib.error.HTTPError) as caught:
                self.get(path, key=False)
            self.assertEqual(caught.exception.code, 403)
        with self.assertRaises(urllib.error.HTTPError):
            self.get("/", key=False, cookie=f"{console.COOKIE}=wrong")

    def test_opening_the_printed_address_keeps_the_key_in_a_cookie(self):
        class NoRedirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, *args):
                return None
        opener = urllib.request.build_opener(NoRedirect)
        with self.assertRaises(urllib.error.HTTPError) as caught:
            opener.open(f"{self.base}/?k={self.console.token}", timeout=10)
        self.assertEqual(caught.exception.code, 303)
        cookie = caught.exception.headers["Set-Cookie"]
        self.assertIn("HttpOnly", cookie)
        with self.get("/", key=False, cookie=cookie.split(";")[0]) as r:
            self.assertIn(b"<title>Laser</title>", r.read())

    def test_status_preview_scenes_and_a_command(self):
        reply = self.post("/api/command", {"line": "e 3"})
        self.assertEqual(reply["reply"], ["ok"])
        self.assertEqual(self.console.settings, {"e": "e 3"})
        with self.get("/api/status") as r:
            st = json.loads(r.read())
        self.assertEqual(st["controls"]["energy"], 3)
        self.assertIn("log", st)
        with self.get("/api/preview.png") as r:
            self.assertIn(r.status, (200, 204))
        with self.get("/api/scenes") as r:
            names = {s["name"] for s in json.loads(r.read())}
        self.assertIn("blade_storm", names)

    def test_a_refused_command_is_not_remembered(self):
        self.post("/api/command", {"line": "f lasers"})
        self.assertNotIn("f", self.console.settings)

    def test_apply_is_refused_near_the_countdown(self):
        with mock.patch.object(self.runner, "status", return_value={"lock": None, "next_lock": 100.0, "t": 0.0}):
            self.console.restart = lambda settings: None
            with self.assertRaisesRegex(ValueError, "countdown"):
                self.console.apply()


    def test_apply_is_refused_while_the_laser_is_off_held_or_the_lights_switching(self):
        """A restart would undo panic or a pause, and kill a Govee run halfway."""
        self.console.restart = lambda settings: None
        far = {"lock": None, "next_lock": 10_000.0, "t": 0.0}
        for extra, why in (({"panicked": True}, "panicked"), ({"held": True}, "held"),
                           ({"govee": {"busy": True}}, "Govee")):
            with self.subTest(why=why), mock.patch.object(self.runner, "status", return_value={**far, **extra}):
                with self.assertRaisesRegex(ValueError, why):
                    self.console.apply()

    def test_apply_after_the_countdown_is_allowed(self):
        """After the last lock window there is no next one (None, never Infinity, which breaks the phone's JSON)."""
        console.Console._refuse_now({"lock": None, "next_lock": None, "t": 0.0})

    def test_apply_looks_again_after_its_check(self):
        """The check takes a while: if the night got close to the countdown meanwhile, it does not restart."""
        restarted = []
        self.console.restart = lambda settings: restarted.append(settings)
        done = mock.Mock(returncode=0, stdout="", stderr="")
        with mock.patch.object(console.subprocess, "run", return_value=done), \
                mock.patch.object(self.runner, "status", return_value={"lock": None, "next_lock": 100.0, "t": 0.0}):
            self.console._apply()
        self.assertEqual(restarted, [])
        self.assertEqual(self.console.apply_state["stage"], "failed")
        self.assertIn("countdown", self.console.apply_state["detail"])

    def test_status_is_valid_json_after_the_countdown(self):
        import json
        with mock.patch.object(self.runner, "_next_lock_start", return_value=float("inf")):
            st = self.runner.status()
        json.loads(json.dumps(st, allow_nan=False))
        self.assertIsNone(st["next_lock"])

    def test_a_failed_restart_lets_apply_run_again(self):
        """A restart that fails (instead of replacing the process) says so; Apply isn't stuck at "restarting"."""
        async def broken(settings):
            raise RuntimeError("could not close the link")
        self.console.restart = broken
        done = mock.Mock(returncode=0, stdout="", stderr="")
        far = {"lock": None, "next_lock": 10_000.0, "t": 0.0}
        with mock.patch.object(console.subprocess, "run", return_value=done), \
                mock.patch.object(self.runner, "status", return_value=far):
            self.console._apply()
            for _ in range(50):
                if self.console.apply_state["stage"] != "restarting":
                    break
                time.sleep(0.02)
        self.assertEqual(self.console.apply_state["stage"], "failed")
        self.assertIn("could not close the link", self.console.apply_state["detail"])

class HelperTests(unittest.TestCase):
    def test_beam_colour_finds_thin_lines(self):
        from PIL import Image, ImageDraw
        img = Image.new("RGB", (480, 480))
        ImageDraw.Draw(img).line([(0, 240), (480, 240)], fill=(255, 0, 255), width=1)
        self.assertEqual(console.beam_colour(img), "#ff00ff")
        self.assertIsNone(console.beam_colour(Image.new("RGB", (480, 480))))

    def test_claude_runs_without_a_parent_sessions_variables(self):
        env = {"CLAUDECODE": "1", "CLAUDE_CODE_SESSION_ID": "x", "ANTHROPIC_BASE_URL": "http://proxy",
               "CLAUDE_CODE_OAUTH_TOKEN": "t", "PATH": "/bin"}
        with mock.patch.dict(console.os.environ, env, clear=True):
            self.assertEqual(console.claude_env(), {"CLAUDE_CODE_OAUTH_TOKEN": "t", "PATH": "/bin"})

    def test_describe_tool(self):
        self.assertEqual(console.describe_tool("Edit", {"file_path": str(console.ROOT / "shows/night.py")}),
                         "Editing shows/night.py")
        self.assertEqual(console.describe_tool("Bash", {"command": "ls"}), "Running ls")


if __name__ == "__main__":
    unittest.main()
