"""The icon kit: every pictogram must be small enough to send fast, stay inside the wall, have steps that differ
(so it can be animated by sending the next one on a beat) and a firmware motion; and a picture must land on its word."""

import unittest

from lightelf import art, show
from shows import icons, motion


class Kit(unittest.TestCase):
    def test_every_icon_is_small_and_inside_the_wall(self):
        self.assertGreaterEqual(len(icons.ICONS), 25)
        for name, ic in icons.ICONS.items():
            for k in range(ic.steps):
                points = icons.icon(name, k, size=300)
                self.assertLessEqual(len(points), 70, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(points), 300 * 1.25, f"{name} {k}")
                self.assertEqual(points[0][2], 0, f"{name} {k}: starts with a blanked move")
                self.assertTrue(any(p[2] for p in points), f"{name} {k}")

    def test_every_icon_animates(self):
        """Two or more steps that are not the same drawing, and a motion the projector runs by itself."""
        for name, ic in icons.ICONS.items():
            self.assertGreaterEqual(ic.steps, 2, name)
            frames = [icons.icon(name, k) for k in range(ic.steps)]
            for k in range(ic.steps):                                    # each step differs from the one before it
                self.assertNotEqual(frames[k], frames[k - 1], f"{name} {k}")
            self.assertTrue(ic.motion.get(5) or ic.motion.get(11) or any(v >= 128 for v in ic.motion.values()), name)
            self.assertTrue(ic.note, name)

    def test_it_is_placed_coloured_and_mirrored(self):
        a = icons.icon("runner", 0, ("green", "white"), size=100)
        b = icons.icon("runner", 0, ("green", "white"), size=200, x=50, y=-20)
        for p, q in zip(a, b):                                           # twice the size, moved (to the rounding of a point)
            self.assertLessEqual(abs(2 * p[0] + 50 - q[0]) + abs(2 * p[1] - 20 - q[1]), 2)
        self.assertEqual({p[2] for p in a}, {0, art.COLORS["green"], art.COLORS["white"]})
        self.assertEqual([-p[0] for p in icons.icon("flag", 0, mirror=True)], [p[0] for p in icons.icon("flag", 0)])
        rainbow = icons.icon("skull", 0, icons.PALETTE, each=True)
        self.assertGreaterEqual(len({p[2] for p in rainbow if p[2]}), 5)
        self.assertGreater(len(icons.icon("ecg", 0, steps=4)), 2 * len(icons.icon("ecg", 0)))     # more points: it draws on more slowly

    def test_double_vision_is_two_copies_apart(self):
        one = icons.icon("eye", 0, ("white", "white"), size=200)
        two = icons.double_vision(one, 20, ("cyan", "red"), rise=5)
        self.assertEqual(len(two), 2 * len(one))
        back, front = two[:len(one)], two[len(one):]
        self.assertEqual({p[2] for p in back}, {0, art.COLORS["red"]})
        self.assertEqual({p[2] for p in front}, {0, art.COLORS["cyan"]})
        self.assertTrue(all(b[0] - f[0] == 40 and f[1] - b[1] == 10 for b, f in zip(back, front)))
        self.assertEqual(len(icons.double_vision(one, 0)), len(one))                               # together again: one copy
        ghost = icons.double_vision(one, 20, back=one[:8])
        self.assertEqual(len(ghost), len(one) + 8)


class OnTheWord(unittest.TestCase):
    def score(self):
        return motion.Score(motion.Grid(120), lambda n, beat=0: 2.0 * n + 0.5 * beat)

    def test_a_picture_is_whole_as_its_word_starts_and_a_written_part_starts_then(self):
        s = self.score()
        a, b, c = icons.icon("heart"), icons.icon("skull"), icons.icon("ecg", 0, steps=4)
        cue = s.picture("a heart, a skull, a trace", [(10.0, a), (10.6, b), (10.7, c, "write")], {5: 110}, text="x", role="line 1")
        out = lambda k: cue.at - (len(cue.points) - 1 - k) / motion.WIRE
        (t1, k1, h1), (t2, k2, h2), (t3, k3, h3) = cue.lands
        self.assertEqual((h1, h2, h3), ("whole", "whole", "write"))
        self.assertAlmostEqual(out(k1), 10.0, delta=0.005)
        self.assertAlmostEqual(out(k2), 10.6, delta=0.01)
        self.assertAlmostEqual(out(k3), 10.7, delta=0.02)
        self.assertEqual(cue.points[k1][:2], a[-1][:2])
        self.assertEqual((cue.text, cue.role), ("x", "line 1"))
        self.assertLessEqual(len(show.encode(cue).points), 160)

    def test_a_frame_too_big_for_the_wall_is_shrunk_to_fit(self):
        cue = self.score().picture("too big", [(5.0, icons.icon("flag", size=300, x=150))], {11: 140})
        self.assertLessEqual(art.frame_bounds(cue.points), art.PROJECTOR_LIMIT)
        show.encode(cue)

    def test_parts_too_far_apart_for_one_frame_are_refused(self):
        with self.assertRaises(ValueError):
            self.score().picture("two frames' worth", [(5.0, icons.icon("eye")), (7.0, icons.icon("eye"))])


if __name__ == "__main__":
    unittest.main()
