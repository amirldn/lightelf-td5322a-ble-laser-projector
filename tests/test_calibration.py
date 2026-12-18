import unittest

from lightelf import calibration
from lightelf.calibration import Calibration
from lightelf.protocol import parse_settings_block, settings_command


class Transform(unittest.TestCase):
    def test_no_calibration_changes_nothing(self):
        points = [[10, 20, 1, 0], [-340, 340, 2, 0]]
        self.assertIs(Calibration().apply(points), points)
        self.assertIs(Calibration(size=60).apply(points), points)      # size is the projector's job

    def test_shift_and_rotate(self):
        self.assertEqual(Calibration(x=20, y=-10).apply([[0, 0, 1, 0]]), [[20, -10, 1, 0]])
        self.assertEqual(Calibration(rotate=90).apply([[100, 0, 1, 0]]), [[0, 100, 1, 0]])

    def test_keystone_v_narrows_the_top_and_keeps_the_middle(self):
        top, bottom, middle = Calibration(keystone_v=0.2).apply([[300, 300, 1, 0], [300, -300, 1, 0], [0, 0, 1, 0]])
        self.assertLess(top[0], 300)
        self.assertGreater(bottom[0], 300)
        self.assertEqual(middle[:2], [0, 0])

    def test_keystone_h_narrows_the_right(self):
        right, left = Calibration(keystone_h=0.2).apply([[300, 300, 1, 0], [-300, 300, 1, 0]])
        self.assertLess(right[1], left[1])

    def test_nothing_leaves_the_projector_space(self):
        out = Calibration(x=200, scale=1.5).apply([[340, 340, 1, 0], [-340, -340, 1, 0]])
        self.assertTrue(all(abs(c) <= calibration.LIMIT for p in out for c in p[:2]))

    def test_colours_and_flags_ride_along(self):
        self.assertEqual(Calibration(x=1).apply([[0, 0, 7, 3]])[0][2:], [7, 3])


class Settings(unittest.TestCase):
    def test_a_size_change_keeps_every_other_setting(self):
        before = parse_settings_block(settings_command(dmx_address=7, display_size=100, xy=6, red=102, green=102,
                                                       blue=102, light=2, cfg=255, power=1, cmd_new_type=False))
        after = parse_settings_block(calibration.settings_with(before, display_size=55))
        self.assertEqual(after.display_size, 55)
        for name in ("dmx_address", "channel", "xy", "red", "green", "blue", "light", "cfg", "power"):
            self.assertEqual(getattr(after, name), getattr(before, name), name)


class Saved(unittest.TestCase):
    def test_round_trip(self):
        import tempfile
        from pathlib import Path
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "calibration.json"
            room = Calibration(size=60, x=12.5, keystone_v=0.1)
            room.save(path)
            self.assertEqual(calibration.load(path), room)
            self.assertEqual(calibration.load(Path(d) / "missing.json"), Calibration())


if __name__ == "__main__":
    unittest.main()
