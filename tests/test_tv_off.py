import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons
from shows.tracks import tv_off as song


class BroadcastTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        cls.local = song.cues()

    def test_schedule(self):
        for cues in (self.plain, self.local):
            for before, after in zip(cues, cues[1:]):
                self.assertGreaterEqual(after.at - before.at, .48)
                self.assertGreaterEqual(after.slack, .10)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertEqual(c.cnf[5], 0)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION)
        for i in range(4):
            self.assertLessEqual(art.frame_bounds(icons.icon("raster_collapse", i, size=300)), 375)

    def test_both_grids_and_calls(self):
        for n, measured in zip(song.DROPS, (9.26, 47.66, 105.26, 124.95, 181.98), strict=True):
            i = next(i for i, c in enumerate(self.local) if abs(c.at - measured) < .01)
            self.assertAlmostEqual(self.local[i].at, song.bar(n))
            self.assertEqual(self.local[i - 1].kind, show.BLACKOUT)
            self.assertTrue(show.is_program(self.local[i]))
            if n in (51, 75):
                call = self.local[i + 1]
                # The no-lyrics picture replaces the spoken caption. Its smaller
                # packet starts later while retaining the same scheduled landing.
                if call.text:
                    self.assertLess(call.send_start - measured, .65)
                self.assertGreater(self.local[i + 2].at - call.at, 1.4)
        hits = {c.line_index: c.at for c in self.local if hasattr(c, "line_index")}
        for line, time in ((2, 11.12), (18, 49.52), (42, 107.12), (53, 135.04),
                           (55, 140.99), (76, 193.26), (78, 196.83)):
            self.assertAlmostEqual(hits[line], time, delta=.015)

    def test_private_page(self):
        page = Path(song.__file__).resolve().parents[2] / "music/tv-off-lyrics.txt"
        self.assertEqual(song.LYRICS_FILE, page)
        self.assertFalse(any(getattr(c, "text", None) for c in self.plain))
        self.assertFalse(song._words("unexpected replacement"))
        if page.is_file():
            selected = [c for c in self.local if getattr(c, "text", None)]
            self.assertEqual(len(selected), 22)
            self.assertEqual(len({c.line_index for c in selected}), 22)
            self.assertEqual(len({tuple(map(tuple, c.points)) for c in selected}), 22)
            self.assertEqual(song._words(None), song._words(page.read_text()))
            for word in {c.text for c in selected}:
                self.assertNotIn(word, song.slot_report().upper())
                self.assertFalse(any(word in c.label.upper() for c in self.local))

    def test_variety(self):
        cues = self.local
        self.assertGreaterEqual(len({c.id for c in cues if c.id.startswith("logo:")}), 4)
        for n, look in song.BUILTINS.items():
            i = next(i for i, c in enumerate(cues) if c.id == look)
            self.assertAlmostEqual(cues[i].at, song.bar(n))
            self.assertGreaterEqual(cues[i + 1].at, song.bar(n + 2))
        self.assertTrue(all(show.is_program(c) for c in cues if song.bar(28) <= c.at < song.bar(36)))
        self.assertGreaterEqual(len({c.label for c in cues if c.label.startswith("Antenna")}), 8)
        peak = []
        for c in cues:
            colors = {s.channels.get("color") for s in getattr(c, "scenes", ()) if s.group != "dots"}
            if len(colors) > 3 or len({p[2] for p in c.points or [] if p[2]}) > 3:
                peak.append(c.at)
        self.assertEqual(peak, [song.bar(song.PEAK)])
