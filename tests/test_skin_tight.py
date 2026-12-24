"""Skin Tight: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen"] * 79)      # made up: as many lines as the real page


class SkinTight(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("skin-tight")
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

    def test_the_hearts_hit_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_both_choruses_open_on_the_locked_hearts(self):
        opens = {round(row[0], 1) for row in self.track.LINES if row[1] == "two_hearts"}
        for n in (17, 53):
            self.assertIn(round(self.track.bar(n), 1), opens)


if __name__ == "__main__":
    unittest.main()
