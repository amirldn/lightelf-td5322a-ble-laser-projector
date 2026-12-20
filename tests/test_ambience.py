import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import ambience, ambience_titles, brand, settings


class AmbienceTests(unittest.TestCase):
    def test_title_keeps_the_full_local_name(self):
        with patch.object(settings, "PARTY_NAME", "SAM'S NYE FLAT PARTY"):
            self.assertEqual(ambience._title(), settings.PARTY_NAME)
        with patch.object(settings, "PARTY_NAME", "OPEN HOUSE"):
            self.assertEqual(ambience._title(), "OPEN HOUSE")

    def test_busy_frames_preserve_the_title_strokes(self):
        with patch.object(settings, "PARTY_NAME", "SAM'S NYE FLAT PARTY"):
            for steps, y in ((ambience_titles.title_lagoon(), 66), (ambience_titles.title_meter(), 65)):
                frame = steps[2].points
                self.assertLessEqual(len(frame), art.DRAW_POINT_BUDGET)
                self.assertEqual([p for p in frame if p[1] > 0], ambience_titles._type(y=y))

    def test_aerial_cuts_leave_a_complete_wall_sequence(self):
        for name, (factory, *_) in ambience.SET_PIECES.items():
            with self.subTest(name=name):
                wall = factory(haze=False)
                air = factory()
                self.assertEqual([s.hold for s in wall], [s.hold for s in air])
                self.assertTrue(all(s.scenes is None for s in wall))
                changes = [(i, a, b) for i, (a, b) in enumerate(zip(air, wall)) if a != b]
                self.assertLessEqual(len(changes), 1)
                for i, aerial, replacement in changes:
                    self.assertTrue(0 < i < len(wall) - 1)
                    self.assertTrue(replacement.points and replacement.motion)
                    if not aerial.scenes:
                        self.assertTrue(6 <= len(aerial.points) <= 40)
                        self.assertTrue(aerial.motion)

    def test_build_each_variant(self):
        for name, (factory, *_) in ambience.SET_PIECES.items():
            for palette in brand.PALETTES:
                for haze in (False, True):
                    with self.subTest(name=name, palette=palette, haze=haze):
                        cues = []
                        at = 0
                        for step in factory(palette, haze=haze):
                            if step.scenes:
                                cue = show.program(at, step.label, step.scenes)
                            elif step.points:
                                self.assertTrue(step.motion)
                                cue = show.frame(at, step.label, step.points, step.motion)
                            else:
                                cue = show.blackout(at, step.label)
                            cues.append(cue)
                            at += step.hold
                        self.assertTrue(3 <= len(cues) <= 6)
                        self.assertTrue(20 <= at <= 55)
                        show.build(cues, assume_builtin_before=True)
