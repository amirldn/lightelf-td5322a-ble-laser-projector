"""Risk It All: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from lightelf.spotify import PlayerState
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven twelve"] * 35)    # made up: as many lines as the real page


class RiskItAll(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("risk-it-all")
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

    def test_the_die_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_beams_stay_out_of_the_gaps_in_the_bass(self):
        for gap in self.track.GAPS:
            first, last = self.track.bar(gap.start), self.track.bar(gap.stop)
            inside = [c.label for c in self.sung if first - .01 <= c.at < last - .01]
            self.assertFalse([label for label in inside if label.startswith("beams")], gap)

    def test_the_walker_only_goes_forward_and_is_across_at_the_end(self):
        steps = [k for _, (name, k, _) in sorted(self.track.SCENES.items()) if name == "tightrope"]
        self.assertEqual(steps, sorted(steps))
        self.assertEqual(self.track.SCENES[max(self.track.SCENES)][:2], ("tightrope", 5))

    def test_the_chorus_comes_back_on_the_same_beats(self):
        starts = [at for at, name, k, _, _ in self.track.LINES if (name, k) == ("falling_glass", 2)]
        gaps = [(b - starts[0]) / self.track.BAR for b in starts]
        for got, want in zip(gaps, (0, 48, 80), strict=True):
            self.assertAlmostEqual(got, want, places=1)

    def test_spotify_finds_it(self):
        library = songs.Library(names=["risk-it-all"], log=lambda *_: None, mix=True)
        state = PlayerState(True, "R" * 22, "Risk It All (feat. Maverick Sabre)", "SHY FX", 211.2, 1.0)
        self.assertEqual(library.find(state).name, "risk-it-all")


if __name__ == "__main__":
    unittest.main()
