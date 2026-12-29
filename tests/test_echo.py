"""Echo: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from lightelf.spotify import PlayerState
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven twelve"] * 35)    # made up: as many lines as the real page


class Echo(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("echo")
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

    def test_the_word_or_the_person_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_beams_stay_out_of_the_gaps_in_the_bass(self):
        for gap in self.track.GAPS:
            first, last = self.track.bar(gap.start), self.track.bar(gap.stop)
            inside = [c.label for c in self.sung if first - .01 <= c.at < last - .01]
            self.assertFalse([label for label in inside if label.startswith("beams")], gap)

    def test_every_cut_off_line_is_answered_on_the_next_bar(self):
        asked = [at for at, name, _, _, _ in self.track.LINES if name == "trapped"]
        words = [self.track.bar(n) for n, (name, _, _) in (self.track.SCENES | self.track.HITS).items() if name == "echo_word"]
        for at in asked:
            self.assertTrue(any(1.2 < word - at < 1.5 for word in words), at)

    def test_somebody_only_goes_further_into_the_maze(self):
        self.assertEqual([k for _, name, k, _, _ in self.track.LINES if name == "echo_maze"], [0, 1, 2])

    def test_spotify_finds_it(self):
        library = songs.Library(names=["echo"], log=lambda *_: None, mix=True)
        self.assertEqual(library.find(PlayerState(True, "E" * 22, "Echo", "RSCL", 134.4, 1.0)).name, "echo")


if __name__ == "__main__":
    unittest.main()
