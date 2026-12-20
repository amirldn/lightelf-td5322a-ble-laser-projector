"""The room's haze setting also applies to scenes that alternate graphics and aerials."""

import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import brand, library, night, scenes


class AmbienceIntegration(unittest.TestCase):
    def test_expanded_packs_are_registered_and_spread_over_the_night(self):
        entries = library.find(kind="scene", tags={"ambience"})
        self.assertEqual(len(entries), 66)
        phase_names = {phase.name for phase in night.PHASES if phase.start >= night.SONG_SHOWS_START}
        scheduled = set()
        for entry in entries:
            scene = scenes.SCENES[entry.id.partition(":")[2]]
            self.assertTrue(set(scene.only) <= phase_names)
            if scene.only:
                scheduled.update(scene.only)
                allowed = {phase.name for phase in night.PHASES if scene.kind in phase.kinds
                           and phase.energy[0] <= scene.energy <= phase.energy[1]}
                self.assertTrue(set(scene.only) <= allowed, (entry.id, scene.only, allowed))
        self.assertEqual(scheduled, phase_names)

    def test_every_ambience_scene_fits_with_and_without_haze(self):
        plan = night.NightPlan()
        for scene in scenes.SCENES.values():
            if "ambience" not in scene.tags:
                continue
            for palette in brand.PALETTES:
                with self.subTest(scene=scene.name, palette=palette):
                    durations = []
                    for haze in (True, False):
                        steps = scene.for_room(palette, haze=haze)
                        durations.append(sum(step.hold for step in steps))
                        cues = plan._steps(steps, scene.name)
                        at = 0.0
                        for cue in cues:
                            cue.at = at
                            at += cue.hold
                            if cue.kind == show.FRAME:
                                self.assertLessEqual(art.frame_bounds(cue.points), art.PROJECTOR_LIMIT)
                                self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
                        self.assertGreaterEqual(len(cues), 3)
                        self.assertLessEqual(len(cues), 6)
                        self.assertTrue(20 <= at <= 55)
                        show.build(cues, assume_builtin_before=True)
                    self.assertAlmostEqual(*durations)

    def test_auto_and_operator_selection_use_the_rooms_haze_setting(self):
        def wall(_):
            return [brand.Step("Wall alternative", brand.knot(), {8: 145}, 8)]

        def with_haze(_):
            return [brand.seq("lighthouse", 8)]

        scene = scenes.SceneDef("test_ambience", with_haze, 2, "knot")
        scene.without_haze = wall
        start = night.clock("22:40")
        with patch.dict(scenes.SCENES, {scene.name: scene}):
            for haze, expected in ((True, show.BUILTIN), (False, show.FRAME)):
                with self.subTest(haze=haze):
                    plan = night.NightPlan(haze=haze)
                    plan.play_scene(scene.name, start)
                    self.assertEqual(plan.queue[0].kind, expected)
                    plan.queue.clear()
                    plan._queue_scene(plan.phase_at(start), start, name=scene.name)
                    self.assertEqual(plan.queue[0].kind, expected)
