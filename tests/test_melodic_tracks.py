"""Checks for the tracks using the shared melodic score, with no private media required."""

import unittest

from lightelf import art, show
from shows import motion, songs

# Peak bass onset (seconds), number of scored entrances, first Program shape.
PEAKS = {
    "time-goes-by": (88.280, 3, "lines", motion.HOURGLASS),
    "lpstd93": (85.955, 6, "lines", motion.WEDGES),
    "good-morning": (138.025, 9, "arcs", motion.SUN),
    "e-motions": (105.110, 5, "arcs", motion.SWIRL),
    "vex-oh": (136.535, 5, "lines", motion.PINWHEEL),
    "picture-in-my-mind": (37.355, 5, "arcs", motion.IRIS),
    "what-if-i-go": (134.420, 3, "lines", motion.SHARDS),
    "firefly": (140.780, 2, "arcs", motion.PETALS),
    "mr-valentine": (132.025, 3, "arcs", motion.BLOOM),
}
PAGE = "# private metadata\n\n" + ("orbit " * 16 + "\n") * 80


class MelodicShows(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tracks = {slug: songs.load(slug) for slug in PEAKS}
        cls.scores = {(slug, page): track.cues(page) for slug, track in cls.tracks.items() for page in ("", PAGE)}

    def test_private_word_anchors_and_picture_fallback(self):
        for slug, track in self.tracks.items():
            with self.subTest(slug=slug):
                sung = self.scores[slug, PAGE]
                words = [c for c in sung if getattr(c, "role", "") == "voice"]
                self.assertEqual([c.lands[0][0] for c in words], list(track.VOCALS))
                self.assertGreaterEqual(len(words), 14)
                for cue in words:
                    self.assertTrue(cue.text.startswith("ORBIT"))
                    self.assertNotIn("ORBIT", cue.label)
                self.assertNotIn("ORBIT", track.slot_report(PAGE, words=False))
                fallback = self.scores[slug, ""]
                self.assertFalse(any(getattr(c, "role", "") == "voice" for c in fallback))
                self.assertTrue(any(c.label == "signature" for c in fallback))
                self.assertTrue(any(c.label.startswith("haze:") for c in fallback))
                self.assertGreaterEqual(len({c.look for c in fallback if c.label.startswith("logo:")}), 3)

    def test_wire_budget_and_credits(self):
        for (slug, page), cues in self.scores.items():
            with self.subTest(slug=slug, lyrics=bool(page)):
                track = self.tracks[slug]
                self.assertGreaterEqual(min(c.slack for c in cues[1:]), .099)
                for cue in cues:
                    if cue.kind == show.FRAME:
                        self.assertLessEqual(len(cue.points), 160)
                        self.assertLessEqual(art.frame_bounds(cue.points), 340)
                cards = tuple(c.text for c in cues if getattr(c, "role", "") == "credit")
                self.assertEqual(cards, track.CREDITS)
                self.assertEqual(cues[-1].kind, show.BLACKOUT)
                self.assertLess(cues[-1].at, track.DURATION - .5)

    def test_first_light_and_follow_through(self):
        for (slug, page), cues in self.scores.items():
            with self.subTest(slug=slug, lyrics=bool(page)):
                track = self.tracks[slug]
                peak, count, group, picture = PEAKS[slug]
                indices = [i for i, c in enumerate(cues) if getattr(c, "role", "") == "impact"]
                self.assertEqual(len(indices), count)
                for n, i in zip(track.DROPS, indices):
                    dark, hit, answer = cues[i-1:i+2]
                    pickup = slug == "good-morning" and n == track.PEAK
                    if pickup:
                        self.assertEqual(dark.role, "sub")
                        dark = cues[i-2]
                    self.assertEqual(dark.kind, show.BLACKOUT)
                    self.assertGreater(hit.at - dark.at, 1)
                    self.assertEqual(hit.at, track.IMPACTS[n][0])
                    self.assertTrue(show.is_program(hit))
                    # A list after the sub is already in Program mode.
                    self.assertEqual(len(hit.commands), 1 if pickup else 2)
                    self.assertGreaterEqual(len(hit.scenes), 6)
                    first = hit.scenes[1]  # firmware plays scene 1 first
                    self.assertFalse(first.channels.keys() & {"zoom", "size", "vflip", "hflip"})
                    self.assertEqual(answer.role, "answer")
                    self.assertAlmostEqual(answer.at - hit.at, .860 if pickup else 2*track.BEAT)
                    self.assertTrue(show.is_program(answer))
                    if n == track.PEAK:
                        self.assertEqual(hit.at, peak)
                        self.assertEqual((first.group, first.picture), (group, picture))

    def test_good_morning_has_a_sub_pickup_then_the_full_drum_loop(self):
        for page in ("", PAGE):
            cues = self.scores["good-morning", page]
            phrase = [c for c in cues if 137 <= c.at < 144]
            self.assertEqual([c.at for c in phrase], [
                137.180, 138.025, 138.885, 139.405, 140.265,
                140.785, 141.645, 142.165, 143.025, 143.545,
            ])
            sub, hit = phrase[:2]
            self.assertEqual(sub.scenes[0].group, "dots")
            self.assertGreaterEqual(sub.scenes[0].seconds, .5)
            self.assertGreater(sub.scenes[1].channels["size"], 0)
            self.assertEqual(hit.scenes[1].channels["color"], motion.WHITE)
            self.assertTrue(all(show.is_program(c) for c in phrase))
            self.assertGreaterEqual(min(c.slack for c in phrase), .12)
