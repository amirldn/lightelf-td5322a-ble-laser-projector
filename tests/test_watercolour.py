"""Watercolour: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from shows import songs

# A made-up page with the same shape as the real one: (header, lines). The last chorus opens with bracketed lines.
SHAPE = [("Verse 1", 4), ("Build", 7), ("Drop", 1), ("Verse 2", 4), ("Drop", 1), ("Chorus", 8), ("Bridge", 4)]
LINE = "one two three four five six seven eight"
PAGE = "\n".join(f"[{name}]\n" + "\n".join([LINE] * n) for name, n in SHAPE)
PAGE += "\n[Chorus]\n" + "\n".join([f"({LINE})"] * 4 + [LINE] * 8)


class Watercolour(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("watercolour")
        cls.sung, cls.silent = cls.track.cues(PAGE), cls.track.cues("")

    def voices(self, cues):
        return [c for c in cues if getattr(c, "role", "") == "voice"]

    def test_every_line_lands_when_it_is_sung(self):
        times = [row[0] for row in self.track.lines()]
        for cues in (self.sung, self.silent):
            self.assertEqual([round(c.at, 2) for c in self.voices(cues)], [round(t, 2) for t in times])

    def test_words_come_only_from_the_page(self):
        for cue, row in zip(self.voices(self.sung), self.track.lines()):
            self.assertEqual(bool(cue.text), row[4] is not None)
            self.assertNotIn("ONE", cue.label)
        self.assertFalse(any(c.text for c in self.voices(self.silent)))
        self.assertNotIn("TWO", self.track.slot_report(PAGE, words=False))

    def test_fits_the_projector_and_ends_dark(self):
        for cues in (self.sung, self.silent):
            self.assertGreaterEqual(min(c.slack for c in cues[1:]), show.MIN_SLACK_SECONDS)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, self.track.DURATION)

    def test_drops_land_on_their_downbeats(self):
        for n in self.track.DROPS:
            self.assertTrue(any(abs(c.at - self.track.bar(n)) < 0.02 for c in self.sung), n)


if __name__ == "__main__":
    unittest.main()
