"""Runway timing, privacy and projector limits."""
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons
from shows.tracks import dior as song


class RunwayTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local = song.cues()
        cls.plain = song.cues("")
        with patch.object(song, "selected", return_value={n: "SAMPLE" for n, *_ in song.CAPTIONS}):
            cls.sample = song.cues("")

    def test_receiving_window(self):
        for cues in (self.local, self.plain, self.sample):
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.at - a.at, .48)
                self.assertGreaterEqual(b.slack, .10)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertEqual(c.cnf[5], 0)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION)
        for k in range(5):
            self.assertLessEqual(art.frame_bounds(icons.icon("couture_window", k, size=300)), 375)

    def test_bass_and_display(self):
        for n, measured in zip(song.DROPS, (13.52, 40.56, 79.44, 108.17, 147.04, 175.77), strict=True):
            self.assertAlmostEqual(song.bar(n), measured, delta=.01)
            i = next(i for i, c in enumerate(self.local) if c.at == song.bar(n))
            self.assertEqual(self.local[i - 1].kind, show.BLACKOUT)
            self.assertTrue(show.is_program(self.local[i]))
            self.assertTrue(self.local[i + 1].label.startswith("Display"))
            self.assertLess(self.local[i + 1].at - song.bar(n), 1.)

    def test_private_page(self):
        path = Path(song.__file__).resolve().parents[2] / "music/dior-lyrics.txt"
        self.assertEqual(path, song.LYRICS_FILE)
        self.assertEqual(song.selected("changed page"), {})
        self.assertFalse(any(getattr(c, "text", None) for c in self.plain))
        self.assertEqual(sum(bool(getattr(c, "text", None)) for c in self.sample), 25)
        self.assertFalse(any("SAMPLE" in c.label for c in self.sample))
        if path.is_file():
            self.assertEqual(song.selected(), song.selected(path.read_text()))
            self.assertFalse(song.selected(path.read_text() + "\nSAMPLE"))
            self.assertEqual(len(song.selected()), 25)
            words = [c for c in self.local if getattr(c, "text", None)]
            self.assertEqual(len({tuple(map(tuple, c.points)) for c in words}), 25)
            self.assertEqual([c.label for c in words], [c.label for c in self.plain if hasattr(c, "line_index")])

    def test_refrain(self):
        anchors = {c.line_index: c.at for c in self.local if hasattr(c, "line_index")}
        for i, seconds in ((8, 27.46), (18, 46.06), (20, 51.13), (24, 59.58),
                           (39, 87.89), (40, 89.58), (61, 127.18), (67, 140.70)):
            self.assertAlmostEqual(anchors[i], seconds, delta=.01)
        for i in (10, 11, 14, 18, 20, 24):
            self.assertAlmostEqual(anchors[i + 43] - anchors[i], 48 * song.BAR)

    def test_variety(self):
        self.assertGreaterEqual(len({c.id for c in self.local if c.id.startswith("logo:")}), 4)
        self.assertTrue(all(show.is_program(c) for c in self.local if c.at < song.bar(8) - 1.14))
        self.assertGreaterEqual(len({c.label for c in self.local if c.label.startswith("Runway")}), 8)
        for n, look in song.BUILTINS.items():
            i = next(i for i, c in enumerate(self.local) if c.id == look)
            self.assertAlmostEqual(self.local[i].at, song.bar(n))
            self.assertGreaterEqual(self.local[i + 1].at, song.bar(n + 2))
        peaks = []
        for c in self.local:
            colors = {s.channels.get("color") for s in getattr(c, "scenes", ()) if s.group != "dots"}
            if len(colors) > 3 or len({p[2] for p in c.points or [] if p[2]}) > 3:
                peaks.append(c.at)
        self.assertEqual(peaks, [song.bar(song.PEAK)])
