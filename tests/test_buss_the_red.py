"""Buss The Red: every line's picture on time, with or without the private page; the light changes in order."""

import unittest
from types import SimpleNamespace

from lightelf import art, overhead, show
from lightelf.calibration import Calibration
from shows import songs

PAGE = "\n".join(f"[{i // 60:02d}:{i % 60:02d}.00] one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen"
                 for i in range(80))                                      # made up: as many lines as the real page


class BussTheRed(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("buss-the-red")
        cls.sung, cls.silent = cls.track.cues(PAGE), cls.track.cues("")

    def voices(self, cues):
        return [c for c in cues if getattr(c, "role", "") == "voice"]

    def test_every_line_lands_when_it_is_said(self):
        for cues in (self.sung, self.silent):
            self.assertEqual([round(c.lands[0][0], 2) for c in self.voices(cues)], [round(row[0], 2) for row in self.track.LINES])

    def test_words_come_only_from_the_page(self):
        self.assertTrue(all(c.text for c in self.voices(self.sung)))
        self.assertFalse(any(c.text for c in self.voices(self.silent)))
        self.assertNotIn("SEVEN", self.track.slot_report(PAGE, words=False))

    def test_fits_the_projector_and_ends_dark(self):
        for cues in (self.sung, self.silent):
            self.assertGreaterEqual(min(c.slack for c in cues[1:]), show.MIN_SLACK_SECONDS)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, self.track.DURATION)

    def test_a_picture_hits_every_drop_and_every_hook(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertTrue(set(self.track.DROPS) <= set(self.track.HITS))
        self.assertEqual(len(hits), len(self.track.HITS))
        for at, n in zip(hits, sorted(self.track.HITS)):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_light_goes_red_amber_green_then_breaks_at_the_end(self):
        rows = [(self.track.bar(n), k) for n, (name, k, _) in self.track.SCENES.items() if name == "traffic_light"]
        rows += [(row[0], row[2]) for row in self.track.LINES if row[1] == "traffic_light"]
        steps = [k for _, k in sorted(rows)]
        self.assertEqual(steps[:4], [2, 2, 1, 0])
        self.assertEqual((steps.count(3), steps[-1]), (1, 3))

    def test_every_colour_is_kept_for_the_biggest_drop(self):
        colours = [(row[0], row[3]) for row in self.track.LINES] + [(self.track.bar(n), hit[2]) for n, hit in self.track.HITS.items()]
        used = [at for at, c in colours if c == self.track.SIX]
        self.assertTrue(used)
        for at in used:
            self.assertTrue(self.track.bar(96) - .01 <= at < self.track.bar(112))

    def test_it_fits_a_room_with_a_cut_off(self):
        out = overhead.enrich(self.sung, self.track.BPM, Calibration(scale=.6, y=179, crop_bottom=-41))
        self.assertFalse(any(show.is_program(c) for c in out))
        self.assertGreaterEqual(min(b.send_start - a.at - show.COMMAND_GAP_SECONDS for a, b in zip(out, out[1:])), show.MIN_SLACK_SECONDS - .001)

    def test_the_song_finds_it(self):
        library = songs.Library(["buss-the-red"], log=lambda *_: None)
        for artist in ("P Money, Whiney", "P Money"):
            playing = SimpleNamespace(track_id="made-up", title="Buss The Red", artist=artist, duration=205.0)
            self.assertEqual(library.name_for(playing), "buss-the-red", artist)


if __name__ == "__main__":
    unittest.main()
