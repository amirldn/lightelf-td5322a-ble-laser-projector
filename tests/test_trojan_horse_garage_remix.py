"""Wire timing and storyboard checks for Quill's Trojan Horse."""
import unittest

from lightelf import show
from shows import icons, library, songs
from shows.tracks import trojan_horse_garage_remix as track


class TrojanHorse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cues = track.cues()

    def test_registration_and_no_lyrics_paths(self):
        slug = "trojan-horse-garage-remix"
        self.assertIs(songs.load(slug), track)
        self.assertIn(slug, songs.Library(names=[slug]).shows)
        default = [(cue.at, cue.label, cue.commands) for cue in self.cues]
        for override in ("", "an untrusted input"):
            self.assertEqual(default, [(cue.at, cue.label, cue.commands) for cue in track.cues(override)])
        self.assertIn("2.635s", track.slot_report(words=False))

    def test_fast_program_impacts_follow_blackout(self):
        timings = (27.670, 90.279, 123.322, 166.801, 184.192, 222.453)
        for n, at in zip(track.DROPS, timings):
            self.assertAlmostEqual(track.bar(n), at, places=3)
            i = next(i for i, cue in enumerate(self.cues) if cue.at == track.bar(n))
            dark, impact = self.cues[i - 1:i + 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(impact.at - dark.at, track.BLACKOUT_LEAD)
            self.assertTrue(show.is_program(impact))
            self.assertGreaterEqual(impact.slack, .10)
            self.assertTrue(impact.label.startswith("Impact"))
        peak = next(c for c in self.cues if c.at == track.bar(track.PEAK))
        self.assertEqual(len({s.channels["color"] for s in peak.scenes}), 8)
        self.assertEqual([c.label for c in self.cues if "Prism" in c.label],
                         ["Impact · Prism opens", "Prism gate"])

    def test_geometry_transfer_and_shared_icons(self):
        previous_frame = float("-inf")
        for cue in self.cues:
            self.assertGreaterEqual(cue.slack if cue.slack is not None else 1, .10, cue.label)
            if cue.kind == show.FRAME:
                self.assertLessEqual(len(cue.points), 160)
                self.assertLessEqual(max(max(abs(x), abs(y)) for x, y, *_ in cue.points), 340)
                self.assertGreaterEqual(cue.at - previous_frame, .48)
                self.assertEqual(cue.cnf[5], 0)
                previous_frame = cue.at
        for name in ("timber_horse", "bay_gate", "cartwheel"):
            self.assertIn(f"icon:{name}", library.LIBRARY)
            for step in range(icons.ICONS[name].steps):
                points = icons.icon(name, step, size=300)
                self.assertLessEqual(max(max(abs(x), abs(y)) for x, y, *_ in points), 375)

    def test_dedicated_haze_and_native_scenes(self):
        start, end = track.HAZE
        haze = [c for c in self.cues if track.bar(start) <= c.at < track.bar(end)]
        self.assertEqual([c.at for c in haze], [track.bar(n) for n in range(start, end)])
        self.assertEqual(len({c.label for c in haze}), 8)
        self.assertTrue(all(show.is_program(c) and c.label.startswith("Haze") for c in haze))
        for begin, stop, look in track.BUILTINS:
            span = [c for c in self.cues if track.bar(begin) <= c.at < track.bar(stop)]
            self.assertEqual(len(span), 1)
            self.assertEqual(span[0].id, look)
            self.assertEqual(span[0].scenes[0].channels.get("size", 0), 0)
        self.assertGreaterEqual(len({c.id for c in self.cues if c.id.startswith("logo:knot")}), 4)
        self.assertEqual([c.at for c in self.cues if c.label.startswith("Voice accent")],
                         [at for at, _ in track.ACCENTS])
