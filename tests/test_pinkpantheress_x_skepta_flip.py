"""Musical landings and safe offline cue budgets for pinkpantheress-x-skepta-flip."""
import unittest

from lightelf import art, show
from shows import icons, library, songs
from shows.tracks import pinkpantheress_x_skepta_flip as track


class ScoreTest(unittest.TestCase):
    def test_local_edit_impact_landings(self):
        cues = track.cues()
        impacts = [(i, cue) for i, cue in enumerate(cues) if cue.label.startswith("Impact")]
        times = (34.977, 81.523, 162.979)
        self.assertEqual(len(impacts), len(times))
        for (i, impact), seconds in zip(impacts, times):
            self.assertAlmostEqual(impact.at, seconds, delta=.001)
            self.assertTrue(show.is_program(impact))
            self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
            self.assertAlmostEqual(impact.at - cues[i - 1].at, track.BLACKOUT_LEAD)
        peak = next(cue for _, cue in impacts if cue.at == track.bar(track.PEAK))
        self.assertEqual(len({scene.channels["color"] for scene in peak.scenes}), 8)

    def test_offline_wire_budget_and_registry(self):
        self.assertIs(songs.load('pinkpantheress-x-skepta-flip'), track)
        cues = track.cues()
        self.assertEqual([(c.at, c.commands) for c in cues], [(c.at, c.commands) for c in track.cues("")])
        self.assertGreaterEqual(min(c.slack for c in cues[1:]), .10)
        self.assertEqual(cues[-1].kind, show.BLACKOUT)
        for cue in cues:
            if cue.kind == show.FRAME:
                self.assertLessEqual(len(cue.points), 160)
                self.assertLessEqual(art.frame_bounds(cue.points), 340)
        name = 'flip_cassette'
        self.assertIn(f"icon:{name}", library.LIBRARY)
        for step in range(icons.ICONS[name].steps):
            self.assertLessEqual(art.frame_bounds(icons.icon(name, step, size=300)), 375)

    def test_eight_haze_bars_and_native_holds(self):
        cues = track.cues()
        a, b = (track.bar(n) for n in track.HAZE)
        haze = [cue for cue in cues if a <= cue.at < b]
        self.assertEqual(len({cue.label for cue in haze}), 8)
        self.assertTrue(all(show.is_program(cue) and cue.label.startswith("Haze") for cue in haze))
        for begin, end, look in track.BUILTINS:
            span = [cue for cue in cues if track.bar(begin) <= cue.at < track.bar(end)]
            self.assertEqual([cue.id for cue in span], [look])
            self.assertEqual(span[0].scenes[0].channels.get("size", 0), 0)
        self.assertGreaterEqual(len({cue.id for cue in cues if cue.id.startswith("logo:knot")}), 4)
