import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows.tracks import off_the_grid as song


class OffTheGridTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local = song.cues()
        cls.instrumental = song.cues("")

    def test_both_paths_fit(self):
        for cues in self.local, self.instrumental:
            for left, right in zip(cues, cues[1:]):
                self.assertGreaterEqual(right.at - left.at, .48)
                self.assertGreaterEqual(right.slack, .1)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                    self.assertLessEqual(len(cue.points), 160)
                    self.assertFalse(cue.cnf[5])
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION)

    def test_private_page_and_fail_closed_selection(self):
        self.assertEqual(song.LYRICS_FILE, Path(song.__file__).resolve().parents[2]
                         / "music" / "off-the-grid-lyrics.txt")
        self.assertFalse(any(getattr(c, "keyword", False) for c in self.instrumental))
        self.assertEqual(song.PICKS.keys(), song.ACCENTS.keys())
        if song.LYRICS_FILE.is_file():
            self.assertEqual({c.line for c in self.local if getattr(c, "keyword", False)},
                             set(song.PICKS))
        fixture = "example\nexample\nexample"
        self.assertFalse(song._words(fixture))
        with patch.object(song, "LYRICS_FILE", Path("/nonexistent/off-the-grid-lyrics.txt")):
            self.assertFalse(song._words(None))
        self.assertNotIn("example", song.slot_report(fixture))
        self.assertEqual([c.label for c in self.local if getattr(c, "line", 0)],
                         [c.label for c in self.instrumental if getattr(c, "line", 0)])

    def test_only_the_approved_position_can_supply_letters(self):
        fingerprint = hashlib.sha256(b"INK").hexdigest()[:16]
        with patch.dict(song.PICKS, {3: (1, 1, fingerprint)}, clear=True):
            page = "example\nexample\nexample ink"
            self.assertEqual(song._words(page), {3: "INK"})
            self.assertFalse(song._words("example\nexample\nink example"))
            self.assertFalse(song._words(page.replace("ink", "unreviewed")))
            self.assertNotIn("ink", song.slot_report(page).lower())
            self.assertEqual([c.label for c in song._fixed(page)],
                             [c.label for c in song._fixed("")])

    def test_hook_switch_and_return(self):
        for n, measured in zip(song.DROPS, (14.06, 41.88, 78.40, 85.36, 196.66, 224.49, 280.14), strict=True):
            idx = next(i for i, q in enumerate(self.local) if q.at == song.bar(n))
            self.assertAlmostEqual(self.local[idx].at, measured, delta=.02)
            self.assertTrue(show.is_program(self.local[idx]))
            self.assertEqual(self.local[idx - 1].kind, show.BLACKOUT)
        accents = {c.line: c for c in self.local if getattr(c, "line", 0)}
        self.assertAlmostEqual(accents[95].at - accents[27].at, 72 * song.BAR, delta=.3)
        self.assertNotEqual(accents[3].points, accents[94].points)
        for cue, after in zip(self.local, self.local[1:]):
            if getattr(cue, "keyword", False):
                self.assertGreaterEqual(after.at - cue.at, .7)
                self.assertAlmostEqual(cue.at, song.bar(song.ACCENTS[cue.line][0]))

    def test_motif_palette_and_programs(self):
        for step in range(5):
            points = song.icons.icon(song.MESH, step, size=300)
            self.assertLessEqual(art.frame_bounds(points), 375)
        peaks = [c.at for c in self.local if len({p[2] for p in c.points or [] if p[2]}) > 3]
        self.assertTrue(peaks)
        self.assertTrue(all(song.bar(161) <= at < song.bar(165) for at in peaks))
        self.assertGreaterEqual(len({q.id for q in self.local if q.id.startswith("logo:")}), 4)
        for n, look in song.BUILTINS.items():
            idx = next(i for i, q in enumerate(self.local) if q.id == look)
            self.assertAlmostEqual(self.local[idx].at, song.bar(n))
            self.assertGreaterEqual(self.local[idx + 1].at, song.bar(n + 2))
        self.assertTrue(all(show.is_program(q) or q.kind == show.BLACKOUT
                            for q in self.local if q.at < song.bar(8)))
