"""The repo must build every show without the private extras: logo SVGs and the vendor Program-mode data."""

from __future__ import annotations

import unittest
from pathlib import Path
from unittest import mock

from lightelf import art, program
from shows import nye_countdown, settings


class NoLogoTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(settings, "LOGO_DIR", Path("/nonexistent/logo/dir"))
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_missing_logo_draws_placeholder_within_limits(self):
        points = nye_countdown.logo("missing.svg", "cyan", size=300, y=50, budget=90)
        self.assertTrue(0 < len(points) <= 90)
        lit = [p for p in points if p[2]]
        self.assertTrue(lit and all(p[2] == art.COLORS["cyan"] for p in lit))
        self.assertTrue(all(abs(p[0]) <= 160 and -110 <= p[1] <= 210 for p in points))

    def test_shows_build_without_logos(self):
        from shows import brand

        self.assertEqual(len(nye_countdown.cues()), len(nye_countdown._cues()))
        for _, points, _ in brand.all_looks():
            self.assertTrue(0 < len(points) <= art.DRAW_POINT_BUDGET)


class LibraryTests(unittest.TestCase):
    """Every scene, sequence and look can be sent, whatever the party is called and with no artwork."""

    def test_library_valid_for_any_party_name_without_logos(self):
        from shows import brand
        from tools import gallery

        for name in ("PARTY", "NYE PARTY", "SAM AND ALEX'S NYE ROOFTOP PARTY"):
            with self.subTest(name=name), mock.patch.object(settings, "LOGO_DIR", Path("/nonexistent/logo/dir")), \
                    mock.patch.object(brand, "PARTY_NAME", name), mock.patch.object(nye_countdown, "PARTY_NAME", name):
                sheets = gallery.library()   # encode() raises on any frame over budget or outside the safe area
                self.assertGreater(sum(len(cues) for cues in sheets.values()), 300)
                self.assertEqual(len(nye_countdown.cues()), len(nye_countdown._cues()))

    def test_scenes_respect_the_house_rules(self):
        from lightelf import show
        from shows import night, scenes

        self.assertGreaterEqual(len(scenes.SCENES), 50)
        for phase in night.PHASES:   # every phase has scenes to play at both ends of its energy range
            fits = [s for s in scenes.SCENES.values() if s.kind in phase.kinds and (not s.only or phase.name in s.only)]
            for energy in phase.energy:
                self.assertTrue(any(s.energy == energy for s in fits), f"{phase.name}: no scene at energy {energy}")
        for name, step in scenes.all_steps():   # the host's rule: nothing from the Christmas group, ever
            for scene in step.scenes or []:
                self.assertNotEqual(scene.group, "christmas", f"{name}: {step.label}")


class PartyNameTests(unittest.TestCase):
    def test_split_name(self):
        split = nye_countdown.split_name
        self.assertEqual(split("NYE PARTY"), ("NYE", "PARTY"))
        self.assertEqual(split("SAM'S NYE ROOF PARTY"), ("SAM'S NYE", "ROOF PARTY"))
        self.assertEqual(split("SAM'S NYE ROOF PARTY", 1), ("SAM'S", "NYE ROOF PARTY"))
        self.assertEqual(split("PARTY"), ("PARTY", ""))

    def test_one_word_name_still_draws(self):
        points = nye_countdown.two_line_name("white", "yellow", 160, 85, name="PARTY")
        self.assertTrue(0 < len(points) <= art.DRAW_POINT_BUDGET)


class ProgramWithoutDataTests(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch.object(program, "DATA_FILE", Path("/nonexistent/program_graphics.json"))
        patcher.start()
        self.addCleanup(patcher.stop)
        program.catalogue.cache_clear()
        self.addCleanup(program.catalogue.cache_clear)

    def test_scenes_need_no_point_data(self):
        self.assertEqual(program.dmx("animation_a", 15), (75, 125))
        self.assertEqual(program.dmx("bright_dots", 3), (30, 50))
        self.assertEqual(program.dmx("christmas", 72), (130, 100))
        self.assertFalse(program.addressable("christmas", 25))
        self.assertFalse(program.addressable("animation_b", 14))
        command = program.scenes_command([program.Scene("lines", 3, 4.0, {"rotate": 200})])
        self.assertTrue(command)

    def test_catalogue_explains_how_to_get_it(self):
        with self.assertRaisesRegex(FileNotFoundError, "FINDINGS"):
            program.catalogue()


class ProgramDataAgreesTests(unittest.TestCase):
    def test_group_counts_match_extracted_data_when_present(self):
        if not program.DATA_FILE.is_file():
            self.skipTest("vendor point data not installed")
        data = program.catalogue()
        self.assertEqual({g: data[g]["count"] for g in program.GROUP_COUNTS}, program.GROUP_COUNTS)


if __name__ == "__main__":
    unittest.main()
