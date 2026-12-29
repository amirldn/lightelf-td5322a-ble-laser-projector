"""Flower In A Hurricane: every sung line gets its picture on time, with or without the private lyrics page."""

import unittest

from lightelf import art, show
from lightelf.spotify import PlayerState
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven twelve"] * 40)    # made up: as many lines as the real page


class FlowerInAHurricane(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("flower-hurricane")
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

    def test_a_picture_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_beams_stay_out_of_the_gaps_in_the_bass(self):
        for gap in self.track.GAPS:
            first, last = self.track.bar(gap.start), self.track.bar(gap.stop)
            inside = [c.label for c in self.sung if first - .01 <= c.at < last - .01]
            self.assertFalse([label for label in inside if label.startswith("beams")], gap)

    def test_the_flower_is_bare_in_the_break_and_open_at_the_end(self):
        flowers = [(n, k) for n, (name, k, _) in self.track.SCENES.items() if name == "storm_flower"]
        self.assertEqual(dict(flowers)[74], 3)
        self.assertEqual([k for n, k in flowers if n >= 109], [4, 4])

    def test_a_pink_vi_when_the_music_comes_back_and_again_near_the_end(self):
        for cues in (self.sung, self.silent):
            found = [c for c in cues if "vice_six" in c.label]
            self.assertEqual([round((c.at - self.track.BAR0) / self.track.BAR) for c in found], [58, 105])
            for cue in found:
                self.assertIn(art.COLORS["purple"], {p[2] for p in cue.points})
                self.assertGreater(cues[cues.index(cue) + 1].at - cue.at, 1.8)      # long enough to be seen

    def test_vice_city_goes_by_between_the_lines_and_the_storm_keeps_its_moments(self):
        for cues in (self.sung, self.silent):
            labels = " ".join(c.label for c in cues if getattr(c, "role", "") != "voice")
            for name in ("palm_sunset", "beach_hotel", "convertible", "wanted_stars", "helicopter", "alligator", "speedboat", "flamingo"):
                self.assertIn(name, labels)
        self.assertEqual({self.track.HITS[n][0] for n in (26, 86)}, {"hurricane"})

    def test_nothing_starts_in_the_held_breath(self):
        inside = [c for c in self.silent if self.track.bar(22) + .1 < c.at < self.track.bar(26) - .1]
        self.assertEqual([c.label for c in inside], ["picture: hurricane"])

    def test_spotify_finds_it(self):
        library = songs.Library(names=["flower-hurricane"], log=lambda *_: None, mix=True)
        state = PlayerState(True, "H" * 22, "Flower In A Hurricane (feat. Tame Impala, SZA, King Gizzard & The Lizard Wizard)",
                            "Justice", 224.9, 1.0)
        self.assertEqual(library.find(state).name, "flower-hurricane")


if __name__ == "__main__":
    unittest.main()
