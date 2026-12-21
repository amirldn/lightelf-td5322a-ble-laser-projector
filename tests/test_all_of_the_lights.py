import unittest

from lightelf import art, show
from shows.tracks import all_of_the_lights as song


def shape(cue):
    return tuple((x, y) for x, y, *_ in cue.points)


class WindowTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.local = song.cues()
        cls.plain = song.cues("")

    def test_delivery_and_program_only(self):
        for cues in (self.local, self.plain):
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION)
            self.assertGreaterEqual(min(c.slack for c in cues[1:]), .10)
            self.assertGreaterEqual(len({c.id for c in cues if c.id.startswith("logo:")}), 4)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertLessEqual(len(c.points), 160)
                    self.assertFalse(c.cnf[5])
                elif c.kind == show.BUILTIN:
                    self.assertTrue(show.is_program(c))
            for n, look in song.BUILTINS.items():
                i = next(i for i, c in enumerate(cues) if c.id == look)
                self.assertAlmostEqual(cues[i].at, song.bar(n))
                self.assertGreater(cues[i+1].at - cues[i].at, 2.)

    def test_two_relays_have_ten_distinct_silhouettes(self):
        for cues in (self.local, self.plain):
            fixtures = [(c, d) for c, d in zip(cues, cues[1:]) if c.label.startswith("Lamp ")]
            self.assertEqual(len({shape(c) for c, _ in fixtures}), 10)
            for (cue, following), t in zip(fixtures, (82.83, 83.68, 84.52, 85.37, 86.21,
                                                      136.92, 137.76, 138.61, 139.45, 140.30), strict=True):
                self.assertAlmostEqual(cue.at, t, delta=.01)
                self.assertLessEqual(len(cue.points), 46)
                self.assertGreater(following.send_start - cue.at, .44)

    def test_downbeats_and_single_prism_hit(self):
        for cues in (self.local, self.plain):
            peaks = []
            for c in cues:
                colors = {s.channels.get("color") for s in getattr(c, "scenes", ()) if s.group != "dots"}
                if max(len(colors), len({p[2] for p in c.points or () if p[2]})) > 3:
                    peaks.append(c.at)
            self.assertEqual(peaks, [song.bar(song.PEAK)])
            for n, t in zip(song.DROPS, (27.91, 81.99, 136.07, 190.16, 257.76), strict=True):
                i = next(i for i, c in enumerate(cues) if c.at == song.bar(n))
                self.assertAlmostEqual(cues[i].at, t, delta=.01)
                self.assertEqual(cues[i-1].kind, show.BLACKOUT)
                self.assertTrue(show.is_program(cues[i]))
                self.assertEqual(cues[i].scenes[1].channels["color"], song.m.WHITE)
                self.assertNotEqual(cues[i].scenes[1].group, "dots")

    def test_caption_guard_and_title_variations(self):
        self.assertFalse(song._words("unrelated page"))
        panels = [c for c in self.plain if hasattr(c, "line_index")]
        self.assertEqual(len(panels), 47)
        self.assertTrue(all(c.points and not c.text for c in panels))
        titles = [c for c in self.plain if getattr(c, "text", None)]
        self.assertEqual(len({shape(c) for c in titles}), 13)
        if song.LYRICS_FILE.is_file():
            self.assertFalse(song._words(song.LYRICS_FILE.read_text() + "changed"))
            private = [c for c in self.local if hasattr(c, "line_index")]
            self.assertEqual(len(private), 47)
            self.assertTrue(all(c.text and c.text not in c.label.upper() for c in private))
            self.assertEqual([c.line_index for c in private], list(range(47)))
            self.assertAlmostEqual(private[2].at, 30.51)
            self.assertAlmostEqual(private[3].at, 32.63)
