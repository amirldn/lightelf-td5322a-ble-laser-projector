"""Design and transport checks for the local Headlines edition."""

from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from lightelf import show

from shows.tracks import headlines as track


class HeadlinesTest(unittest.TestCase):
    def test_grid_and_program_hits(self):
        cues = track.cues("")
        for n, measured in zip(track.DROPS, (63.185, 138.969, 189.493)):
            hit = next(cue for cue in cues if getattr(cue, "drop", None) == n)
            previous = cues[cues.index(hit) - 1]
            self.assertAlmostEqual(hit.at, measured, delta=.010)
            self.assertEqual(previous.dark_drop, n)
            self.assertAlmostEqual(hit.at - previous.at, .72)
            self.assertTrue(show.is_program(hit))
            self.assertEqual(len(hit.commands), 1)
        rainbow = [
            cue for cue in cues
            if any(scene.channels.get("flow", 0) == 217 for scene in getattr(cue, "scenes", []))
        ]
        self.assertEqual([cue.at for cue in rainbow], [track.bar(track.PEAK)])

    def test_phrase_coverage_and_frame_budget(self):
        for local in ("", None):
            with self.subTest(local=local):
                cues = track.cues(local)
                phrases = {cue.phrase: cue for cue in cues if getattr(cue, "phrase", None)}
                self.assertEqual(set(phrases) | track.BUILTIN_PHRASES.keys(),
                                 set(range(1, len(track.PHRASES) + 1)))
                for index, cue in phrases.items():
                    at = track.PHRASES[index - 1][0]
                    self.assertAlmostEqual(cue.at, at, delta=.01)
                    self.assertAlmostEqual(cue.lands[0][0], at)
                for index, n in track.BUILTIN_PHRASES.items():
                    cue = next(cue for cue in cues if getattr(cue, "look", "") == track.BUILTINS[n])
                    self.assertLessEqual(cue.at, track.PHRASES[index - 1][0])
                    self.assertLess(track.PHRASES[index - 1][0], cue.at + cue.hold)
                self.assertGreater(min(cue.slack for cue in cues[1:]), .10)
                self.assertGreaterEqual(min(b.at - a.at for a, b in zip(cues, cues[1:])), .48)
                show.build(cues, draw_mode_switch=True)
                self.assertTrue(all(len(cue.points or []) <= 160 for cue in cues))
                self.assertTrue(all(max(abs(x), abs(y)) <= 340
                                    for cue in cues for x, y, *_ in (cue.points or [])))

    def test_local_captions_and_fallback(self):
        self.assertEqual(track.captions("fallback fixture"), {})
        self.assertEqual(track.captions("\n".join(["FILLER"] * len(track.PHRASES))), {})
        with TemporaryDirectory() as folder, patch.object(track, "LYRICS", Path(folder) / "absent.txt"):
            fallback = track.cues()
        self.assertFalse(any(getattr(cue, "phrase", None) and getattr(cue, "text", None)
                             for cue in fallback))
        if not track.LYRICS.is_file():
            self.skipTest("The private lyrics page is optional.")
        self.assertEqual(track.LYRICS.name, "headlines-lyrics.txt")
        word_cues = [cue for cue in track.cues() if getattr(cue, "phrase", None)
                     and getattr(cue, "text", None)]
        self.assertEqual({cue.phrase for cue in word_cues}, set(track.WORD_CLIPS))
        self.assertTrue(all(cue.text not in cue.label for cue in word_cues))

    def test_looks_and_credits(self):
        cues = track.cues("")
        looks = {getattr(cue, "look", None) for cue in cues}
        self.assertTrue(set(track.LOGOS.values()) <= looks)
        self.assertTrue(set(track.HAZE) <= looks)
        self.assertGreaterEqual(sum(bool(look and look.startswith("seq:")) for look in looks), 8)
        self.assertTrue(set(track.BUILTINS.values()) <= looks)
        haze_span = [cue for cue in cues if track.bar(64) <= cue.at < track.bar(72)]
        self.assertTrue(all(getattr(cue, "look", None) in track.HAZE
                            or show.is_program(cue) for cue in haze_span))
        self.assertEqual([cue.label for cue in cues[-2:]], ["artist credit", "title credit"])


if __name__ == "__main__":
    unittest.main()
