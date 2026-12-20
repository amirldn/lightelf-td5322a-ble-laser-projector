import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, songs
from shows.tracks import father_stretch_my_hands_pt_1 as song


class DaybreakTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local = song.cues()
        cls.plain = song.cues("")

    def test_delivery(self):
        for cues in (self.local, self.plain):
            for prev, cue in zip(cues, cues[1:]):
                self.assertGreaterEqual(cue.at - prev.at, .48)
                self.assertGreaterEqual(cue.slack, .10)
                if cue.kind == show.FRAME:
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
                    self.assertLessEqual(len(cue.points), 160)
                    self.assertFalse(cue.cnf[5])
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION)
        for phase in range(2):
            self.assertLessEqual(art.frame_bounds(icons.icon("splashed_tee", phase, size=300)), 375)

    def test_page(self):
        self.assertIs(songs.load("father-stretch-my-hands-pt-1"), song)
        page = Path(song.__file__).resolve().parents[2] / "music/father-stretch-my-hands-pt-1-lyrics.txt"
        self.assertEqual(song.LYRICS_FILE, page)
        plain = [c for c in self.plain if hasattr(c, "line_index")]
        self.assertEqual(len(plain), 17)
        self.assertTrue(all(c.points and not c.text for c in plain))
        if page.is_file():
            self.assertEqual(song._words(None), song._words(page.read_text()))
            self.assertEqual(song._words(page.read_text() + "\nchanged"), {})
            selected = [c for c in self.local if getattr(c, "text", None)]
            self.assertEqual(len(selected), 17)
            self.assertEqual(len({tuple(map(tuple, c.points)) for c in selected}), 17)
            for cue, following in zip(self.local, self.local[1:]):
                if getattr(cue, "text", None):
                    end = following.send_start if following.kind == show.FRAME else following.at
                    self.assertGreaterEqual(end - cue.at, 1.0)
            for c in selected:
                self.assertNotIn(c.text, song.slot_report().upper())
                self.assertFalse(any(c.text in q.label.upper() for q in self.local))
            times = {c.line_index: c.at for c in selected}
            for line, time in ((4, 31.59), (5, 35.21), (9, 52.21), (16, 75.37),
                               (30, 103.29), (34, 120.19)):
                self.assertAlmostEqual(times[line], time, delta=.02)

    def test_stage(self):
        for cues in (self.local, self.plain):
            self.assertGreaterEqual(len({c.id for c in cues if c.id.startswith("logo:")}), 4)
            beams = [c for c in cues if c.at < song.bar(8)]
            self.assertTrue(all(show.is_program(c) for c in beams))
            self.assertGreaterEqual(len({c.label.split()[-1] for c in beams}), 8)
            for n, look in song.BUILTINS.items():
                i = next(i for i, c in enumerate(cues) if c.id == look)
                self.assertAlmostEqual(cues[i].at, song.bar(n))
                self.assertGreaterEqual(cues[i + 1].at, song.bar(n + 2))
            for n, time in zip(song.DROPS, (34., 50.99, 101.96, 118.95), strict=True):
                self.assertAlmostEqual(song.bar(n), time, delta=.01)
                i = next(i for i, c in enumerate(cues) if c.at == song.bar(n))
                self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                self.assertTrue(show.is_program(cues[i]))
                self.assertLess(cues[i + 1].send_start - time, 1.0)
            peaks = []
            for cue in cues:
                colors = {s.channels.get("color") for s in getattr(cue, "scenes", ()) if s.group != "dots"}
                if max(len(colors), len({p[2] for p in cue.points or () if p[2]})) > 3:
                    peaks.append(cue.at)
            self.assertEqual(peaks, [song.bar(song.PEAK)])
