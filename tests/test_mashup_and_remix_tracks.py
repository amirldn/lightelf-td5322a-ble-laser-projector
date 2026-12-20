"""Pin the authored audio entrances and repeatable no-lyrics path."""
import unittest

from lightelf import art, show
from shows import icons, library, motion, songs


TRACKS = (
    ("now-its-gone-x-gas-me-up", (13.980, 55.720, 125.286)),
    ("glue-x-say-it-right", (16.515, 46.515, 76.515, 91.515, 106.515, 136.515, 151.515)),
    ("higher-4-u-ukg-edit", (44.940, 137.249, 192.634)),
    ("which-one-esentrik-remix", (16.062, 48.061, 128.061)),
    ("the-days-sudley-remix", (48.960, 54.391, 76.117, 103.274, 119.568)),
)


class MashupAndRemixScoreTests(unittest.TestCase):
    def test_bass_returns_have_fast_program_hits_out_of_dark(self):
        for slug, expected in TRACKS:
            with self.subTest(song=slug):
                song = songs.load(slug)
                cues = song.cues()
                drops = [i for i, cue in enumerate(cues) if cue.label == "Dark before bass return"]
                self.assertEqual(len(drops), len(expected))
                for i, at in zip(drops, expected):
                    dark, hit = cues[i:i + 2]
                    self.assertEqual(dark.kind, show.BLACKOUT)
                    self.assertTrue(show.is_program(hit), hit.label)
                    self.assertAlmostEqual(hit.at, at, delta=.008)
                    self.assertGreaterEqual(hit.at - dark.at, 1.17)
                    self.assertLessEqual(hit.seconds, .73)

    def test_registry_budgets_and_look_coverage(self):
        for slug, _ in TRACKS:
            with self.subTest(song=slug):
                self.assertIn(slug, songs.BESPOKE)
                song = songs.load(slug)
                cues = song.cues()
                self.assertEqual([(cue.at, cue.commands) for cue in cues],
                                 [(cue.at, cue.commands) for cue in song.cues("")])
                self.assertGreaterEqual(min(cue.slack for cue in cues[1:]), .10)
                self.assertEqual(cues[-1].kind, show.BLACKOUT)
                self.assertTrue(any(cue.label.startswith("Credits ·") for cue in cues[-5:]))
                for cue in (cue for cue in cues if cue.kind == show.FRAME):
                    self.assertLessEqual(len(cue.points), 160)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
                self.assertIn(f"icon:{song.MOTIF}", library.LIBRARY)
                for step in range(icons.ICONS[song.MOTIF].steps):
                    standard = icons.icon(song.MOTIF, step, size=300, steps=3)
                    self.assertLessEqual(art.frame_bounds(standard), 375)
                looks = {getattr(cue, "look", "") for cue in cues}
                self.assertGreaterEqual(sum(look.startswith("logo:knot_") for look in looks), 4)
                self.assertGreaterEqual(sum(look.startswith("beam:") for look in looks), 8)
                self.assertEqual(sum(cue.label.startswith("Native ·") for cue in cues), 2)
                a, b = song.HAZE
                self.assertGreaterEqual(b - a, 8)
                haze = [cue for cue in cues if song.bar(a) <= cue.at < song.bar(b)]
                self.assertFalse(any(cue.kind == show.FRAME for cue in haze))

    def test_only_the_peak_runs_the_full_program_palette(self):
        for slug, _ in TRACKS:
            with self.subTest(song=slug):
                song = songs.load(slug)
                rainbows = [
                    cue for cue in song.cues()
                    if show.is_program(cue)
                    and set(motion.RAINBOW).issubset({scene.channels.get("color") for scene in cue.scenes})
                ]
                self.assertEqual(len(rainbows), 1)
                self.assertIn("Peak ·", rainbows[0].label)
