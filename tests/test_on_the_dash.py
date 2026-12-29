"""On the Dash: every line's picture on time, with or without the private page; the police car only ever falls behind."""

import unittest
from types import SimpleNamespace

from lightelf import art, show
from shows import songs

PAGE = "\n".join(["one two three four five six seven eight nine ten eleven"] * 137)   # made up: as many lines as the real page


class OnTheDash(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.track = songs.load("on-the-dash")
        cls.sung, cls.silent = cls.track.cues(PAGE), cls.track.cues("")

    def voices(self, cues):
        return [c for c in cues if getattr(c, "role", "") == "voice"]

    def test_every_line_lands_when_it_is_said(self):
        for cues in (self.sung, self.silent):
            lands = [round(c.lands[0][0], 2) for c in self.voices(cues)]
            self.assertEqual(lands, [round(row[0], 2) for row in self.track.LINES])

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

    def test_a_picture_hits_every_drop(self):
        hits = [c.at for c in self.sung if getattr(c, "role", "") == "impact"]
        self.assertEqual(len(hits), len(self.track.DROPS))
        for at, n in zip(hits, self.track.DROPS):
            self.assertAlmostEqual(at, self.track.bar(n), delta=0.02)

    def test_the_police_car_falls_behind_until_the_mirror_is_empty(self):
        rows = [(row[0], row[2]) for row in self.track.LINES if row[1] == "getaway_mirror"]
        rows += [(self.track.bar(n), k) for n, (name, k, _) in self.track.SCENES.items() if name == "getaway_mirror"]
        steps = [k for _, k in sorted(rows)]
        self.assertEqual(steps, sorted(steps))
        self.assertEqual((steps[0], steps[-1]), (0, 3))

    def test_every_colour_waits_for_the_last_chorus(self):
        colours = [(row[0], row[3]) for row in self.track.LINES]
        colours += [(self.track.bar(n), c) for rows in (self.track.SCENES, self.track.HITS) for n, (_, _, c) in rows.items()]
        for at, c in colours:
            if c == self.track.SIX:
                self.assertGreaterEqual(at, self.track.bar(self.track.PEAK) - 0.01)

    def test_it_wins_over_an_automatic_show_of_a_renamed_file(self):
        library = songs.Library(["on-the-dash"], log=lambda *_: None)
        automatic = SimpleNamespace(TITLE=self.track.TITLE, ARTIST=self.track.ARTIST, AUDIO="music/another-name.mp3",
                                    DURATION=self.track.DURATION, cues=lambda: self.silent)
        library.add("another-name", automatic)
        playing = SimpleNamespace(track_id="spotify:local:a::b:183", title=self.track.TITLE, artist=self.track.ARTIST, duration=183.0)
        self.assertEqual(library.name_for(playing), "on-the-dash")
        automatic.DURATION += 1.0                                        # another recording: nothing is guessed
        self.assertIsNone(library.name_for(playing))


if __name__ == "__main__":
    unittest.main()
