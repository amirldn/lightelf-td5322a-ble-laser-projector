"""Wayfinding signage: every scene can be sent for any setting, arrows point where the settings say, the words
come from shows/settings.py (overridable, with no private file needed), and the night plays it at safe times."""

from __future__ import annotations

import importlib.util
import sys
import types
import unittest
from pathlib import Path
from unittest import mock

from lightelf import art, show
from shows import night, settings, signage

DEFAULTS = dict(SIGNAGE=True, MIRROR_X=False, DRAW_BOARD_SIDE="right", DRAW_BOARD_LOCATION="", CHIP_SIDE="none",
                CHIP_LOCATION="", CHIP_BAND="NYE '26", CHIP_NAMES=(), PARTY_NAME="NYE PARTY",
                LOGO_DIR=Path("/nonexistent/logo/dir"))


def load_settings(local: dict | None):
    """shows/settings.py loaded afresh, with settings_local absent (None) or replaced by `local`."""
    fake = None
    if local is not None:
        fake = types.ModuleType("shows.settings_local")
        fake.__dict__.update(local)
    with mock.patch.dict(sys.modules, {"shows.settings_local": fake}):
        spec = importlib.util.spec_from_file_location("settings_under_test", Path(settings.__file__))
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    return module


class SignageCase(unittest.TestCase):
    def use(self, **overrides):
        """Generic defaults (never the private settings_local values), plus overrides."""
        values = {**DEFAULTS, "SIGNAGE_TEXT": load_settings(None).SIGNAGE_TEXT, **overrides}
        for key, value in values.items():
            patcher = mock.patch.object(settings, key, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def frames(self, name, t=-3 * 3600.0):
        steps = signage.build(name, "ice", t)
        self.assertTrue(4 <= len(steps) <= 24, f"{name}: {len(steps)} steps")
        self.assertLess(signage.seconds(steps), 60, name)
        for step in steps:
            self.assertIsNone(step.scenes)
            if step.points is not None:
                show.encode(show.frame(0, f"{name}: {step.label}", step.points, step.motion))   # raises if unsendable
        return steps


class SettingsTests(SignageCase):
    def test_defaults_need_no_private_file(self):
        s = load_settings(None)
        self.assertEqual((s.DRAW_BOARD_SIDE, s.CHIP_SIDE, s.DRAW_BOARD_LOCATION, s.CHIP_LOCATION), ("right", "none", "", ""))
        self.assertIn("draw_ask", s.SIGNAGE_TEXT)

    def test_local_overrides_and_partial_text(self):
        s = load_settings({"CHIP_SIDE": "left", "CHIP_LOCATION": "BY THE STAIRS", "SIGNAGE_TEXT": {"draw_go": ("HAVE A", "GO")}})
        self.assertEqual((s.CHIP_SIDE, s.CHIP_LOCATION), ("left", "BY THE STAIRS"))
        self.assertEqual(s.SIGNAGE_TEXT["draw_go"], ("HAVE A", "GO"))
        self.assertEqual(s.SIGNAGE_TEXT["draw_ask"], load_settings(None).SIGNAGE_TEXT["draw_ask"])   # the rest kept

    def test_words_come_from_settings(self):
        self.use(DRAW_BOARD_LOCATION="in the corner by the decks", CHIP_LOCATION="by the front door")
        self.assertEqual(signage.say("draw_where"), ["THE BOARD'S", "IN THE CORNER", "BY THE DECKS"])
        self.assertEqual(signage.say("chip_where"), ["GRAB YOURS", "BY THE", "FRONT DOOR"])
        self.assertEqual(signage.pairs(signage.say("chip_where")), [["GRAB YOURS"], ["BY THE", "FRONT DOOR"]])
        with mock.patch.dict(settings.SIGNAGE_TEXT, {"draw_go": "over here"}):
            self.assertTrue(any("OVER HERE" in step.label.upper() or step.points for step in signage.build("draw_ask")))
            self.assertEqual(signage.say("draw_go"), ["OVER HERE"])

    def test_no_location_means_no_location_line(self):
        self.use()
        self.assertEqual(signage.say("draw_where"), [])
        self.assertEqual(signage.say("chip_where"), [])


class DirectionTests(SignageCase):
    def test_side_sign_and_the_one_mirror_switch(self):
        self.use()
        self.assertEqual([signage.side_sign(s) for s in ("right", "left", "none", "behind", "RIGHT")], [1, -1, 0, 0, 1])
        with mock.patch.object(settings, "MIRROR_X", True):
            self.assertEqual([signage.side_sign(s) for s in ("right", "left", "none")], [-1, 1, 0])

    def test_chevrons_point_the_way_they_say(self):
        for sign in (1, -1):
            points = signage.chevrons(sign, lit=1, count=1)
            lit = [p for p in points if p[2]]
            tip = max(lit, key=lambda p: sign * p[0])
            self.assertTrue(all(sign * tip[0] >= sign * p[0] for p in lit))
            self.assertEqual(abs(tip[1]), 0)                       # the point of a '>' is its middle
        right = signage.arrow("right")
        self.assertGreater(max(p[0] for p in right if p[1] == 0 and p[2]), 100)

    def lit_x(self, steps, word):
        return [p[0] for step in steps if word in step.label and step.points for p in step.points if p[2]]

    def test_board_beam_lands_on_the_board_side(self):
        for side, sign in (("right", 1), ("left", -1)):
            self.use(DRAW_BOARD_SIDE=side)
            xs = [step.points[1][0] for step in self.frames("draw_beam") if "steps across" in step.label]
            self.assertEqual(xs, sorted(xs, reverse=sign < 0))
            self.assertGreater(sign * xs[-1], 250)

    def test_none_drops_the_arrows_and_keeps_the_reminder(self):
        self.use(DRAW_BOARD_SIDE="none", CHIP_SIDE="none")
        for name in signage.SCENES:
            labels = [step.label for step in self.frames(name)]
            self.assertFalse(any("chevrons" in label or "behind you" in label for label in labels), name)
        self.use(CHIP_SIDE="behind", CHIP_LOCATION="BY THE FRONT DOOR")
        self.assertTrue(any("behind you" in step.label for step in self.frames("chip_flip")))
        self.use(CHIP_SIDE="left")
        self.assertTrue(any("march" in step.label for step in self.frames("chip_flip")))

    def test_chip_rolls_towards_its_side(self):
        for side, sign in (("right", 1), ("left", -1)):
            self.use(CHIP_SIDE=side)
            rolls = [step for step in self.frames("chip_flip") if "rolls" in step.label]
            centres = [sum(p[0] for p in s.points[:13]) / 13 for s in rolls]
            self.assertEqual(centres, sorted(centres, reverse=sign < 0))


class LibraryTests(SignageCase):
    def test_every_scene_valid_for_every_setting(self):
        cases = [dict(), dict(DRAW_BOARD_SIDE="left", CHIP_SIDE="left", MIRROR_X=True),
                 dict(DRAW_BOARD_SIDE="none", CHIP_SIDE="behind", CHIP_LOCATION="BY THE FRONT DOOR"),
                 dict(DRAW_BOARD_LOCATION="IN THE CORNER BY THE WINDOW BEHIND THE BIG SOFA", CHIP_SIDE="right",
                      CHIP_LOCATION="ON THE TABLE BY THE FRONT DOOR",
                      PARTY_NAME="SAM AND ALEX'S NYE ROOFTOP PARTY", CHIP_BAND="NEW YEAR'S EVE 2026")]
        for case in cases:
            with self.subTest(case=case):
                self.use(**case)
                for name in signage.SCENES:
                    for t in (-3 * 3600.0, -40 * 60.0, 2 * 3600.0):
                        self.frames(name, t)

    def test_two_languages(self):
        """The board is cyan/white with a yellow pencil; the chip is green and gold. Never each other's arrows."""
        self.use(CHIP_SIDE="right")
        green, cyan = 2, 5
        for name, (_, _, family) in signage.SCENES.items():
            arrows = [step for step in self.frames(name) if "march" in step.label]
            self.assertTrue(arrows, name)
            colours = {p[2] for step in arrows for p in step.points if p[2]}
            self.assertIn(cyan if family == "draw" else green, colours, name)
            self.assertNotIn(green if family == "draw" else cyan, colours, name)


class SpinnerTests(SignageCase):
    def test_empty_roster_keeps_the_normal_schedule_and_a_generic_preview(self):
        self.use()
        self.assertEqual(load_settings(None).CHIP_NAMES, ())
        self.assertEqual(len(night.sign_slots()), len(night.SIGNS))
        self.assertEqual(self.frames("chip_spinner")[-1].points, signage.guest_chip("2027"))

    def test_numbered_and_split_labels_land_still_inside_the_rim(self):
        names = ("SAM1", "SAM2", "DJ\nALEX", "CHARLOTTE")
        self.use(CHIP_NAMES=(*names, " SAM1 ", "   "), CHIP_SIDE="right")
        steps = self.frames("chip_spinner")
        reveals = [s for s in steps if "disc settles" in s.label]
        self.assertCountEqual([s.points for s in reveals], [signage.guest_chip(n) for n in names])
        self.assertEqual(sum(s.motion == {7: 175} for s in steps), len(names))
        for step in reveals:
            self.assertIsNone(step.motion)
            self.assertGreaterEqual(step.hold, 3)
            self.assertLessEqual(len(step.points), art.DRAW_POINT_BUDGET)
            self.assertLessEqual(art.frame_bounds(step.points), art.PROJECTOR_LIMIT)
            ink = [(x, y) for x, y, c, _ in step.points if c == art.COLORS["yellow"]]
            self.assertTrue(ink)
            self.assertTrue(all(x*x + y*y < signage.R_IN**2 for x, y in ink))
        self.assertFalse(any(name in s.label for name in names for s in steps))
        self.assertIn("chevrons", steps[-1].label)
        # Live holds start after each transmission. Even the marching arrows need command slack.
        at = 0.0
        cues = night.NightPlan()._steps(steps, "spinner")
        for cue in cues:
            cue.at = at + show.encode(cue).seconds
            at = cue.at + cue.hold
        show.build(cues)

    def test_scheduled_rounds_reveal_all_forty_printed_labels(self):
        names = tuple(f"G{i:02}" for i in range(40))
        self.use(CHIP_NAMES=names)
        plan = night.NightPlan(seed=17)
        revealed = []
        for slot in night.SPINNER_TIMES:
            plan.play_scene("chip_spinner", night.clock(slot))
            revealed.extend(c.points for c in plan.queue if "disc settles" in c.label)
        self.assertCountEqual(revealed, [signage.guest_chip(name) for name in names])

    def test_scheduled_and_manual_rounds_share_a_seeded_shuffle(self):
        names = tuple(f"GUEST{i}" for i in range(8))
        self.use(CHIP_NAMES=names)
        t = night.clock(night.SPINNER_TIMES[0])
        plan = night.NightPlan(seed=17)
        phase = plan.phase_at(t)
        self.assertTrue(plan._sign_due(t))
        plan._queue_sign(phase, t, 20)
        self.assertFalse(plan.queue)
        self.assertEqual(plan.signs[0], (t, "chip_spinner"))
        plan._queue_sign(phase, t, 120)

        def reveals(p):
            return [c.points for c in p.queue if "disc settles" in c.label]

        first = reveals(plan)
        self.assertEqual(len(first), 6)
        plan.play_scene("chip_spinner", t)
        self.assertCountEqual(first + reveals(plan), [signage.guest_chip(n) for n in names])
        for seed in (17, 18):
            other = night.NightPlan(seed=seed)
            other.play_scene("chip_spinner", t)
            self.assertEqual(first == reveals(other), seed == 17)


class NightTests(SignageCase):
    def test_slots_are_safe(self):
        self.use(CHIP_NAMES=("SAM",))
        plan = night.NightPlan()
        (lock_start, lock_end), = plan.lock_windows()
        anchors = [c.at for c in night.anchors()]
        slots = night.sign_slots()
        self.assertEqual(len(slots), len(night.SIGNS) + len(night.SPINNER_TIMES))
        for t, name in slots:
            self.assertIn(name, signage.SCENES)
            self.assertIsNotNone(plan.phase_at(t), name)
            self.assertFalse(lock_start - 240 <= t <= lock_end + 240, f"{name} at {show.when(t)} is in the countdown")
            self.assertTrue(all(not (a - 150 < t < a + 60) for a in anchors), f"{name} at {show.when(t)} crowds an anchor")
            self.assertIn(int(t // 60) % 15, (7,), f"{name}: not in the trough between two moments") if t < 4.5 * 3600 else None
        for (a, first), (b, second) in zip(slots, slots[1:]):
            self.assertGreaterEqual(b - a, 7 * 60)
            self.assertNotEqual(first, second)
        before = [n for t, n in slots if t < 0]
        after = [n for t, n in slots if t > 3600]
        self.assertGreater(sum(n.startswith("draw") for n in before), sum(n.startswith("chip") for n in before))
        self.assertGreater(sum(n.startswith("chip") for n in after), sum(n.startswith("draw") for n in after))

    def test_plan_plays_a_sign_at_its_slot_and_never_twice(self):
        from lightelf.live import SoftContext
        self.use()
        plan = night.NightPlan()
        t = night.clock("21:52") + 5
        plan.next_soft(night.clock("21:51"), SoftContext(900, 0, [], 900))     # enter the phase
        plan.queue.clear()
        cue = plan.next_soft(t, SoftContext(900, 0, [], 900))
        self.assertTrue(cue.id.startswith("scene:draw_portrait:") or cue.kind == show.BLACKOUT, cue.id)
        self.assertTrue(any(c.id.startswith("scene:draw_portrait:") for c in plan.queue))
        self.assertNotIn(night.clock("21:52"), [s[0] for s in plan.signs])
        self.assertTrue(all(s[0] > t - night.SIGN_LATE_SECONDS for s in plan.signs))   # stale slots were dropped

    def test_a_sign_waits_for_room_before_a_hard_cue(self):
        from lightelf.live import SoftContext
        self.use()
        plan = night.NightPlan()
        plan.next_soft(night.clock("21:51"), SoftContext(900, 0, [], 900))
        plan.queue.clear()
        cue = plan.next_soft(night.clock("21:52") + 5, SoftContext(20, 0, [], 900))
        self.assertFalse(cue is not None and cue.id.startswith("scene:draw_portrait"))
        self.assertEqual(plan.signs[0][1], "draw_portrait")                        # still waiting, not lost

    def test_signage_off(self):
        self.use(SIGNAGE=False, CHIP_NAMES=("SAM",))
        self.assertEqual(night.NightPlan().signs, [])


if __name__ == "__main__":
    unittest.main()
