"""The Delilah music show: fits the Bluetooth budget and stays on the song's beat grid."""

import unittest

from lightelf import show
from shows import delilah


class DelilahTest(unittest.TestCase):
    def setUp(self):
        self.cues = delilah.cues()   # show.build raises if any cue can't be sent in time

    def test_looks_land_on_downbeats(self):
        for cue in self.cues:
            if cue.kind == show.BLACKOUT or cue.at < delilah.BAR0:
                continue
            beats = (cue.at - delilah.BAR0) / delilah.BEAT
            self.assertAlmostEqual(beats % 4, 0, places=6, msg=cue.label)

    def test_every_drop_is_set_up_by_darkness(self):
        for n in (19, 43, 59, 107):
            at = delilah.bar(n)
            before = [c for c in self.cues if c.at < at][-1]
            self.assertEqual(before.kind, show.BLACKOUT, f"bar {n}")
            self.assertTrue(any(abs(c.at - at) < 1e-6 for c in self.cues), f"bar {n}")

    def test_beat_lists_keep_time(self):
        from lightelf.program import Scene
        for unit in (delilah.QUARTER, delilah.EIGHTH):
            scenes = delilah.locked(lambda i: ("lines", 17, {}), 16, unit)
            self.assertTrue(all(isinstance(s, Scene) for s in scenes))
            per_bar = sum(s.seconds for s in scenes) / 4 if unit is delilah.QUARTER else sum(s.seconds for s in scenes) / 2
            self.assertLess(abs(per_bar - delilah.BAR), 0.01)

    def test_chained_lists_skip_the_mode_switch(self):
        for prev, cue in zip(self.cues, self.cues[1:]):
            if cue.motion.startswith("program"):
                self.assertEqual(len(cue.commands), 1 if prev.motion.startswith("program") else 2, cue.label)

    def test_ends_dark_before_the_song_does(self):
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, delilah.DURATION)


if __name__ == "__main__":
    unittest.main()
