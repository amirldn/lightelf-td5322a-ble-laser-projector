import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows.tracks import flashing_lights as song


class FlashingLightsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.instrumental = song.cues("")
        cls.local = song.cues()

    def test_wire_budget_and_minimum_send_slack(self):
        for cues in (self.instrumental, self.local):
            for previous, cue in zip(cues, cues[1:]):
                self.assertGreaterEqual(cue.at - previous.at, .48, cue.label)
                self.assertGreaterEqual(cue.slack, .1, cue.label)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                    self.assertEqual(cue.cnf[5], 0, cue.label)
                if hasattr(cue, "scenes"):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)

    def test_every_vocal_slot_builds_with_or_without_words(self):
        for cues in (self.instrumental, self.local):
            voices = [cue for cue in cues if hasattr(cue, "role")]
            self.assertEqual([cue.role for cue in voices], list(range(1, 57)))
            for cue, (n, beat, name) in zip(voices, song.PHRASES, strict=True):
                self.assertAlmostEqual(cue.vocal_at, song.bar(n, beat), delta=.025)
                self.assertEqual(cue.picture, name)
            self.assertAlmostEqual(voices[0].vocal_at, 16.19, places=2)
            self.assertAlmostEqual(voices[4].vocal_at, 43.10, places=2)
            self.assertAlmostEqual(voices[26].vocal_at, 107.62, places=2)
            self.assertEqual(voices[20].picture, "person")
            self.assertAlmostEqual(voices[42].vocal_at - voices[20].vocal_at,
                                   24 * song.BAR, delta=.025)

    def test_runtime_allowlist_and_default_path(self):
        self.assertEqual(song.LYRICS_FILE,
                         Path(song.__file__).resolve().parents[2] / "music" / "flashing-lights-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertEqual(sum(getattr(cue, "keyword", False) for cue in self.local),
                             len(song.KEYWORDS))
        self.assertFalse(any(getattr(cue, "keyword", False) for cue in self.instrumental))
        with patch.dict(song.KEYWORDS, {5: song._fingerprint("wavelength")}, clear=True):
            fixture = "\n".join(["example"] * 4 + ["wavelength"])
            cues = song.cues(fixture)
            self.assertEqual([cue.role for cue in cues if getattr(cue, "keyword", False)], [5])
            self.assertTrue(all("wavelength" not in cue.label.lower() for cue in cues))
            self.assertNotIn("wavelength", song.slot_report(fixture))

    def test_rapid_program_hits_after_darkness(self):
        for n, measured in zip(song.DROPS, (21.51, 148.83, 170.05), strict=True):
            at = song.bar(n)
            i = next(i for i, cue in enumerate(self.instrumental) if abs(cue.at - at) < 1e-7)
            cue = self.instrumental[i]
            self.assertAlmostEqual(cue.at, measured, delta=.011)
            self.assertEqual(self.instrumental[i - 1].kind, show.BLACKOUT)
            self.assertTrue(show.is_program(cue))
            self.assertEqual(cue.scenes[1].picture, song.motion.STAR12)
            self.assertAlmostEqual(cue.scenes[1].seconds, .4)

    def test_palette_peak_logos_builtins_and_credits(self):
        cues = self.instrumental
        prism = []
        for cue in cues:
            frame_colors = {p[2] for p in (cue.points or []) if p[2]}
            scene_colors = {s.channels.get("color") for s in getattr(cue, "scenes", ())
                            if s.group != "dots"}
            if len(frame_colors) > 3 or len(scene_colors) > 3:
                prism.append(cue.at)
        self.assertTrue(prism)
        self.assertTrue(all(song.bar(song.PEAK) <= at < song.bar(song.PRISM_END) for at in prism))
        self.assertEqual(len({cue.id for cue in cues if cue.id.startswith("logo:")}), 4)
        for first, last, look in song.BUILTINS:
            i = next(i for i, cue in enumerate(cues) if cue.id == look)
            self.assertAlmostEqual(cues[i].at, song.bar(first))
            self.assertGreaterEqual(cues[i + 1].at + 1e-7, song.bar(last))
        self.assertTrue(all(show.is_program(cue) or cue.kind == show.BLACKOUT
                            for cue in cues if cue.at < song.bar(8, 1.63)))
        self.assertGreaterEqual(len({cue.label.split(" · ")[0] for cue in cues if " · bar " in cue.label}), 8)
        self.assertEqual([cue.label for cue in cues[-4:-1]],
                         [f"Credit · {artist}" for artist in song.ARTIST.split(", ")]
                         + [f"Credit · {song.TITLE}"])
        self.assertEqual(cues[-1].kind, show.BLACKOUT)
        self.assertLess(cues[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
