import dataclasses
import math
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


class Crop(unittest.TestCase):
    def test_a_line_crossing_the_floor_is_cut_at_it(self):
        out = Calibration(crop_bottom=-100).apply([[0, -300, 0, 0], [0, 300, 7, 0]])
        self.assertEqual(out, [[0, -100, 0, 0], [0, 300, 7, 0]])

    def test_a_cropped_frame_keeps_its_point_count(self):
        dip = [[-300, 0, 0, 0], [-100, 0, 1, 0], [0, -300, 1, 0], [100, 0, 1, 0], [300, 0, 1, 0]]
        for room in (Calibration(crop_bottom=-100), Calibration(crop_bottom=200), Calibration(crop_left=0)):
            out = room.apply(dip)
            self.assertEqual(len(out), len(dip))
            self.assertTrue(all(len(p) == 4 for p in out))

    def test_a_drawing_wholly_inside_keeps_every_line(self):
        room = Calibration(x=1, y=179, rotate=-2.2, scale=0.61, keystone_v=-0.016, keystone_h=-0.032, crop_bottom=-41)
        star = [[round(320 * math.sin(k * 2.856)), round(320 * math.cos(k * 2.856)), 1 if k else 0, 0] for k in range(12)]
        self.assertEqual(room.apply(star), dataclasses.replace(room, crop_bottom=None).apply(star))

    def test_a_line_wholly_below_is_gone_and_nothing_lit_goes_below(self):
        out = Calibration(crop_bottom=-100).apply([[-300, -300, 0, 0], [300, -300, 2, 0], [300, 300, 2, 0], [-300, 300, 2, 0]])
        self.assertTrue(all(p[1] >= -100 for p in out))
        lit = [p for p in out if p[2]]
        self.assertEqual(len(lit), 2)                       # the two lines that stay up

    def test_leaving_and_coming_back_moves_dark(self):
        out = Calibration(crop_right=0).apply([[-100, 0, 0, 0], [100, 0, 1, 0], [100, 100, 1, 0], [-100, 100, 1, 0]])
        self.assertEqual(out, [[-100, 0, 0, 0], [0, 0, 1, 0], [0, 100, 0, 0], [-100, 100, 1, 0]])

    def test_room_is_made_by_giving_up_the_shortest_reentry(self):
        # leaves below the floor twice; the second way back in is the shorter stroke, so that one goes dark
        path = [[-300, 0, 0, 0], [-250, -300, 1, 0], [0, 200, 1, 0], [100, -300, 1, 0], [120, 0, 1, 0]]
        out = Calibration(crop_bottom=-100).apply(path)
        self.assertEqual(len(out), len(path))
        self.assertTrue(all(p[1] >= -100 for p in out if p[2]))

    def test_everything_outside_goes_dark(self):
        out = Calibration(crop_bottom=0).apply([[0, -300, 0, 0], [100, -300, 1, 0]])
        self.assertEqual(len(out), 2)
        self.assertTrue(all(p[2] == 0 for p in out))


class Builtins(unittest.TestCase):
    def test_program_scenes_are_held_small_never_made_bigger(self):
        room = Calibration(builtin_size=60)
        self.assertEqual(room.scene_channels({"color": 80})["size"], 60)
        self.assertEqual(room.scene_channels({"size": 120})["size"], 120)
        self.assertEqual(Calibration().scene_channels({"color": 80}), {"color": 80})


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
