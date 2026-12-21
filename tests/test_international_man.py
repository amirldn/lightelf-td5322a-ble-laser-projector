"""Flight, vocal and flag timing in the 143-second edit. No local assets required."""
import unittest

from lightelf import art, show
from shows.tracks import international_man as song


class Flight(unittest.TestCase):
    def setUp(self):
        self.cues = song.cues("")

    def test_hook_writes_on_every_repeat_without_the_lyrics_file(self):
        # First syllable and the onset of the emphatic final vowel, in seconds.
        marks = [(0.93, 1.825), (8.09, 8.99), (58.24, 59.14), (65.40, 66.30),
                 (101.23, 102.13), (108.40, 109.30), (115.56, 116.46), (122.72, 123.62)]
        pairs = [(cue, nxt) for cue, nxt in zip(self.cues, self.cues[1:])
                 if getattr(cue, 'text', '') == song.TITLE.upper() and cue.at < 140]
        self.assertEqual(len(pairs), len(marks))
        for (cue, nxt), (start, vowel) in zip(pairs, marks):
            with self.subTest(at=vowel):
                self.assertAlmostEqual(cue.send_start, start, delta=.07)
                self.assertAlmostEqual(cue.at, vowel, delta=.09)
                self.assertGreater(nxt.send_start - cue.at, .43)
                self.assertEqual(cue.kind, show.FRAME)
                self.assertEqual(len(cue.points), 109)
                self.assertTrue(all(y > 0 for _, y, *_ in cue.points[:89]))
                self.assertTrue(all(y < 0 for _, y, *_ in cue.points[89:]))
                self.assertFalse(cue.cnf[5])
        self.assertEqual(len({tuple(map(tuple, cue.points)) for cue, _ in pairs}), 7)

    def test_flight_opens_before_first_call(self):
        self.assertEqual(self.cues[0].names, ('departure',))
        self.assertLess(self.cues[0].at, .05)
        self.assertGreater(self.cues[1].send_start - self.cues[0].at, .85)
        self.assertEqual(len([c for c in self.cues if getattr(c, 'names', ()) == ('departure',)]), 2)

    def test_two_roll_calls(self):
        flags = [(c, nxt) for c, nxt in zip(self.cues, self.cues[1:]) if hasattr(c, 'flags')]
        self.assertEqual(flags[0][0].flags, ('BD',))
        self.assertAlmostEqual(flags[0][0].at, 29.46)
        self.assertEqual(next(c.flags for c, _ in flags if c.at > 71), ('TT',))
        route = {code: c for c, _ in flags for code in c.flags}
        self.assertEqual(len(route), 40)
        self.assertAlmostEqual(route['TT'].at, 73.69)
        self.assertTrue({'ENG', 'WLS', 'SCT', 'NE', 'IE'} <= route.keys())
        self.assertFalse({'DO', 'DM', 'NG'} & route.keys())
        self.assertEqual(len({tuple(map(tuple, c.points)) for c, _ in flags}), len({c.flags for c, _ in flags}))
        for cue, nxt in flags:
            self.assertGreaterEqual(nxt.send_start - cue.at, .35)
            self.assertLessEqual(art.frame_bounds(cue.points), 340)
            self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
            self.assertFalse(any(cue.cnf[5:11]))  # no flipping a flag or scrolling it offscreen

    def test_national_geometry(self):
        bd = song.flag('BD').points(300)
        red = [(x, y) for x, y, c, _ in bd if c == art.COLORS['red']]
        self.assertEqual({c for _, _, c, _ in bd}, {0, art.COLORS['red'], art.COLORS['green']})
        self.assertEqual((min(x for x, _ in red), max(x for x, _ in red)), (-75, 45))
        self.assertEqual((min(y for _, y in red), max(y for _, y in red)), (-60, 60))
        self.assertEqual(max(abs(y) for _, y, *_ in bd), 90)
        tt = song.flag('TT').points(300)
        self.assertEqual({c for _, _, c, _ in tt}, {0, art.COLORS['red'], art.COLORS['white']})
        # Screen y is positive upward. The black diagonal has no beam.
        self.assertTrue(all(abs(y + .6*x) > 12 for x, y, *_ in tt))
        self.assertTrue(any(x < 0 and y > 0 and c == art.COLORS['white'] for x, y, c, _ in tt))
        self.assertTrue(any(x > 0 and y < 0 and c == art.COLORS['white'] for x, y, c, _ in tt))
