"""Beautiful Life: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven"] * 69)      # made up: as many lines as the real page


class BeautifulLife(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("beautiful-life")
        cls.sung, cls.silent = cls.track.cues(PAGE), cls.track.cues("")

    def voices(self, cues):
        return [c for c in cues if getattr(c, "role", "") == "voice"]

    def test_every_line_lands_when_it_is_sung(self):
        for cues in (self.sung, self.silent):
            self.assertEqual([round(c.at, 2) for c in self.voices(cues)], [round(row[0], 2) for row in self.track.LINES])

    def test_words_come_only_from_the_page(self):
        self.assertTrue(all(c.text for c in self.voices(self.sung)))
        self.assertFalse(any(c.text for c in self.voices(self.silent)))
        self.assertNotIn("SEVEN", self.track.slot_report(PAGE, words=False))

    def test_fits_the_projector_and_ends_dark(self):
        for cues in (self.sung, self.silent):
            self.assertGreaterEqual(min(c.slack for c in cues[1:]), show.MIN_SLACK_SECONDS)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, self.track.DURATION)

    def test_the_sun_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_balloon_climbs_a_step_at_a_time_in_both_breaks(self):
        for first, last in ((40, 48), (113, 121)):
            steps = [row[2] for row in self.track.LINES
                     if row[1] == "hot_air_balloon" and self.track.bar(first) < row[0] < self.track.bar(last)]
            self.assertEqual(steps, list(range(1, 8)))


if __name__ == "__main__":
    unittest.main()
