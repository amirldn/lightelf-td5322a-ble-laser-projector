from pathlib import Path
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows.tracks import raindance as song


class RaindanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.instrumental = song.cues("")
        with patch.dict(song.KEYWORDS, {1: song._fingerprint("glimmer")}, clear=True):
            cls.with_page = song.cues("# local test fixture\nglimmer")

    def test_wire_budget_and_frame_coordinates(self):
        for cues in (self.instrumental, self.with_page):
            for previous, cue in zip(cues, cues[1:]):
                self.assertGreaterEqual(cue.at - previous.at, .48, cue.label)
                self.assertGreaterEqual(cue.slack, .1, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                    self.assertFalse(cue.cnf[5], cue.label)

    def test_each_page_line_has_a_picture_in_both_paths(self):
        for cues in (self.instrumental, self.with_page):
            pictures = [cue for cue in cues if hasattr(cue, "role")]
            self.assertEqual([cue.role for cue in pictures], [f"L{n:02d}" for n in range(1, 82)])
            for cue, (n, beat, icon) in zip(pictures, song.PHRASES):
                self.assertAlmostEqual(cue.at, song.bar(n, beat), places=6)
                self.assertEqual(cue.picture, icon)
            self.assertAlmostEqual(pictures[0].at, 17.83, places=2)
            self.assertAlmostEqual(pictures[28].at, 91.427, places=2)
        self.assertEqual(sum(getattr(c, "keyword", False) for c in self.with_page), 1)
        self.assertNotIn("glimmer", song.slot_report("glimmer").lower())
        self.assertFalse(any("glimmer" in c.label.lower() for c in self.with_page))

    def test_the_same_refrain_lands_forty_bars_later_with_new_pictures(self):
        for first, second in zip(song.REFRAIN_ONE, song.REFRAIN_TWO, strict=True):
            self.assertEqual(first[:2], (second[0] - 40, second[1]))
        self.assertGreater(sum(first[2] != second[2] for first, second in
                               zip(song.REFRAIN_ONE, song.REFRAIN_TWO, strict=True)), 4)

    def test_local_page_resolves_and_uses_only_selected_tokens(self):
        self.assertEqual(song.LYRICS_FILE.parent.name, "music")
        self.assertEqual(song.LYRICS_FILE.parents[1], Path(song.__file__).resolve().parents[2])
        self.assertEqual(song.LYRICS_FILE.name, "raindance-lyrics.txt")
        if not song.LYRICS_FILE.exists():
            self.skipTest("private local lyrics page is absent")
        cues = song.cues()
        self.assertEqual(sum(getattr(c, "keyword", False) for c in cues), len(song.KEYWORDS))
        self.assertEqual(sum(hasattr(c, "role") for c in cues), len(song.PHRASES))

    def test_returns_have_real_blackouts_and_one_prism(self):
        cues = self.instrumental
        for n, measured in zip(song.DROPS, (54.56, 144.28)):
            i, hit = next((i, c) for i, c in enumerate(cues) if abs(c.at - song.bar(n)) < .001)
            self.assertAlmostEqual(hit.at, measured, places=2)
            self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - cues[i - 1].at, 1.06)
            self.assertTrue(show.is_program(hit))
            self.assertEqual(hit.scenes[1].picture, song.motion.STAR12 if n == song.PEAK else song.motion.STAR8)
            self.assertEqual([step.picture for step in (hit.scenes[2], hit.scenes[0])], [song.motion.RING] * 2)
            self.assertGreaterEqual(cues[i + 1].send_start - hit.at, .45)
        prism = [cue for cue in cues if len({p[2] for p in (cue.points or []) if p[2]}) >= 4
                 or any(sc.channels["color"] in (song.motion.OWN, song.motion.CYCLE)
                        for sc in getattr(cue, "scenes", ()) if "color" in sc.channels)]
        self.assertTrue(prism)
        self.assertTrue(all(song.bar(song.PEAK) <= cue.at < song.bar(song.PRISM_END) for cue in prism))

    def test_haze_builtins_and_credits(self):
        cues = self.instrumental
        self.assertTrue(all(show.is_program(cue) for cue in cues if cue.at < song.bar(7, 2.5)))
        self.assertEqual(len({cue.label.split(" ·")[0] for cue in cues if cue.at < song.bar(7, 2.5)}), 6)
        self.assertEqual(len({cue.id for cue in cues if cue.id.startswith("logo:")}), 4)
        for first, stop, look in song.BUILTINS:
            idx = next(i for i, cue in enumerate(cues) if cue.id == look)
            self.assertAlmostEqual(cues[idx].at, song.bar(first))
            self.assertGreaterEqual(cues[idx + 1].at + .000001, song.bar(stop))
        self.assertEqual([c.label.split(" · ")[-1] for c in cues[-4:-1]], ["DAVE", "TEMS", song.TITLE.upper()])
        self.assertEqual(cues[-1].kind, show.BLACKOUT)
        self.assertLess(cues[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
