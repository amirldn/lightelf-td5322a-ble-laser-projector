"""Fairytale of New York: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from lightelf.spotify import PlayerState
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven twelve"] * 38)    # made up: as many lines as the real page


class Fairytale(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("fairytale")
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

    def test_the_bell_or_the_city_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_beams_stay_out_of_the_gaps_in_the_bass(self):
        for gap in self.track.GAPS:
            first, last = self.track.bar(gap.start), self.track.bar(gap.stop)
            inside = [c.label for c in self.sung if first - .01 <= c.at < last - .01]
            self.assertFalse([label for label in inside if label.startswith("beams")], gap)

    def test_bars_run_forward_through_the_measured_downbeats(self):
        for n, at in self.track.LINES_AT:
            self.assertAlmostEqual(self.track.bar(n), at, places=6)
        bars = [self.track.bar(n) for n in range(176)]
        lengths = [b - a for a, b in zip(bars, bars[1:])]
        self.assertTrue(all(1.45 < x < 1.6 for i, x in enumerate(lengths) if i != 125), lengths)
        self.assertGreater(lengths[125], 2)                          # the stretched bar before the last chorus
        self.assertTrue(self.track.where(self.track.bar(133) + .01).startswith("bar 133.0"))

    def test_the_tree_only_gets_brighter(self):
        steps = [k for _, name, k, _, _ in self.track.LINES if name == "xmas_tree"]
        self.assertEqual(steps, sorted(steps))
        self.assertEqual(steps[-1], 3)

    def test_the_insults_have_no_captions(self):
        shown = {(line, first + i) for *_, (line, first, count) in self.track.LINES for i in range(count)}
        self.assertFalse(shown & {(26, 9), (28, 1), (28, 3), (28, 7)})

    def test_spotify_finds_it(self):
        library = songs.Library(names=["fairytale"], log=lambda *_: None, mix=True)
        state = PlayerState(True, "F" * 22, "Fairytale of New York (feat. Kirsty MacColl)", "The Pogues", 272.5, 1.0)
        self.assertEqual(library.find(state).name, "fairytale")


if __name__ == "__main__":
    unittest.main()
