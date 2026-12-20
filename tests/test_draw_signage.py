"""Check opening pace, location text and the new freehand direction cue."""

from tests.test_signage import SignageCase


class DrawTests(SignageCase):
    def test_opening_is_still_and_address_is_readable(self):
        self.use(DRAW_BOARD_LOCATION="IN THE CORNER BY THE WINDOW")
        lit = [step for step in self.frames("draw_still") if step.points]
        self.assertTrue(all(not step.motion and step.hold >= 4 for step in lit))
        self.assertIn("DRAW YOURSELF", lit[2].label)
        self.assertEqual([step.label for step in lit[3:]],
                         ["Board: THE BOARD'S", "Board: IN THE CORNER", "Board: BY THE WINDOW"])

    def test_pencil_line_follows_mirror_and_drops_tip_without_direction(self):
        for side, mirror, direction in (("left", False, -1), ("left", True, 1), ("none", False, 0)):
            self.use(DRAW_BOARD_SIDE=side, MIRROR_X=mirror)
            arrows = [step for step in self.frames("draw_trail") if "points the way" in step.label]
            self.assertEqual(len(arrows), abs(direction))
            if arrows:
                head = [p[0] for p in arrows[0].points if p[2] == 7]
                self.assertGreater(min(direction * x for x in head), 150)
