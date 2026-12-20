"""The Running Edit's acoustic anchors, private inputs and projector limits."""
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion, songs
from shows.tracks import risky_roadz_running_edit as song


class RunningEditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cues = song.cues()

    def test_registry_and_no_lyric_paths(self):
        self.assertIs(songs.load("risky-roadz-running-edit"), song)
        playlist_track = SimpleNamespace(
            track_id="", title="BBK -  Risky Roadz (ArchiTek's Running Edit)",
            artist="ArchiTek", duration=140.618,
        )
        library = songs.Library(names=["risky-roadz-running-edit"])
        self.assertIsNotNone(library.find(playlist_track))
        for lyric_input in ("", "Unrelated text from an unverified page"):
            with self.subTest(lyric_input=lyric_input):
                expected = [(c.at, c.label, c.commands) for c in self.cues]
                actual = [(c.at, c.label, c.commands) for c in song.cues(lyric_input)]
                self.assertEqual(actual, expected)

    def test_receiving_window(self):
        for prior, cue in zip(self.cues, self.cues[1:]):
            self.assertGreaterEqual(cue.at - prior.at, .48)
            self.assertGreaterEqual(cue.slack, .10)
        for cue in self.cues:
            if cue.kind == show.FRAME:
                self.assertLessEqual(len(cue.points), 160)
                self.assertLessEqual(art.frame_bounds(cue.points), 340)
                self.assertEqual(cue.cnf[5], 0)
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, song.DURATION)

    def test_road_icon_at_canonical_size(self):
        for k in range(icons.ICONS["road_interchange"].steps):
            with self.subTest(k=k):
                points = icons.icon("road_interchange", k, size=300)
                self.assertLessEqual(art.frame_bounds(points), 375)

    def test_acoustic_anchors_and_impact_order(self):
        for n, measured in ((8, 13.764), (62, 106.343)):
            self.assertAlmostEqual(song.bar(n), measured, delta=.018)
            i = next(i for i, cue in enumerate(self.cues) if cue.at == song.bar(n))
            self.assertEqual(self.cues[i - 1].kind, show.BLACKOUT)
            self.assertAlmostEqual(song.bar(n) - self.cues[i - 1].at, 1.13)
            self.assertTrue(show.is_program(self.cues[i]))
            self.assertEqual(self.cues[i + 1].kind, show.FRAME)
            self.assertLessEqual(self.cues[i + 1].at, song.bar(n + 1))
        self.assertAlmostEqual(song.bar(80), 137.20, delta=.01)

    def test_motif_and_beam_variety(self):
        opening = [cue for cue in self.cues if cue.at < song.bar(8) - 1.13]
        self.assertEqual(len(opening), 8)
        self.assertEqual(len({cue.label for cue in opening}), 8)
        self.assertTrue(all(show.is_program(cue) for cue in opening))
        self.assertGreaterEqual(len({cue.id for cue in self.cues if cue.id.startswith("logo:")}), 4)
        for n, look in song.BUILTINS.items():
            i = next(i for i, cue in enumerate(self.cues) if cue.id == look)
            self.assertAlmostEqual(self.cues[i].at, song.bar(n))
            self.assertGreaterEqual(self.cues[i + 1].at, song.bar(n + 2))

    def test_rainbow_uses_a_single_program_list(self):
        with patch.object(show, "program", wraps=show.program) as programs:
            song.cues()
        colorful = []
        for call in programs.call_args_list:
            at, _, scenes = call.args
            scenes = scenes if isinstance(scenes, list) else [scenes]
            colors = {scene.channels.get("color") for scene in scenes if scene.group != "dots"}
            if len(colors) > 3:
                colorful.append(at)
                self.assertEqual(colors, set(motion.RAINBOW))
        self.assertEqual(colorful, [song.bar(song.PEAK)])
