import unittest

from lightelf import show
from shows import icons, motion, songs
from shows.tracks import run_da_riddim as track


class RunDaRiddimTests(unittest.TestCase):
    def setUp(self):
        self.cues = track.cues()

    def test_song_loads_and_uses_the_private_audio_edition_grid(self):
        self.assertIs(songs.load("run-da-riddim"), track)
        self.assertEqual(track.AUDIO, "music/run-da-riddim.mp3")
        self.assertEqual(track.DURATION, 179.091)
        self.assertEqual(track.BPM, 140.0)
        self.assertEqual(track.BAR0, 0.030)
        for n, measured in zip(track.DROPS, (27.459, 56.601, 72.030, 109.744)):
            self.assertAlmostEqual(track.bar(n), measured, delta=.005)

    def test_no_cues_depend_on_a_lyric_file_or_input(self):
        expected = [(c.at, c.label, c.commands) for c in self.cues]
        for unused_input in ("", "Irrelevant input"):
            with self.subTest(lyrics=unused_input):
                actual = track.cues(unused_input)
                self.assertEqual([(c.at, c.label, c.commands) for c in actual], expected)
                self.assertEqual(track.score(unused_input).missed, [])
                self.assertEqual(track.slot_report(unused_input), track.slot_report())
        self.assertEqual(track.score().missed, [])
        self.assertEqual([c.sample for c in self.cues if hasattr(c, "sample")], list(track.ANCHORS))

    def test_cues_fit_the_wire_coordinate_and_point_limits(self):
        for prev, cue in zip(self.cues, self.cues[1:]):
            with self.subTest(cue=cue.label):
                self.assertGreaterEqual(cue.send_start - prev.at - show.COMMAND_GAP_SECONDS, .10)
                self.assertGreaterEqual(cue.at - prev.at, .48)
                self.assertLessEqual(len(cue.points or []), 160)
                self.assertTrue(all(abs(v) <= 340 for p in (cue.points or []) for v in p[:2]))
                if cue.kind == show.FRAME and cue.cnf:
                    self.assertEqual(cue.cnf[5], 0)
        for stage in range(icons.ICONS["staggered_chevrons"].steps):
            points = icons.icon("staggered_chevrons", stage, size=300)
            self.assertLessEqual(max(abs(v) for p in points for v in p[:2]), 375)

    def test_non_vocal_cues_are_bar_aligned_and_motion_is_varied(self):
        for cue in self.cues:
            if cue.kind == show.BLACKOUT or hasattr(cue, "sample"):
                continue
            halfbars = (cue.at - track.BAR0) / track.BAR * 2
            self.assertAlmostEqual(halfbars, round(halfbars), msg=cue.label)
        used = {getattr(c, "look", None) for c in self.cues}
        self.assertGreaterEqual(sum(k.startswith(("beam:", "haze:")) for k in used if k), 8)
        self.assertGreaterEqual(sum(k.startswith("logo:") for k in used if k), 4)
        self.assertEqual(sum(k.startswith("prog:") for k in used if k), 2)
        for n in range(48, 56):
            chunk = [c for c in self.cues if track.bar(n) <= c.at < track.bar(n + 1)]
            self.assertTrue(all(not getattr(c, "text", None) for c in chunk))
        builtins = [c for c in self.cues if c.id.startswith("prog:")]
        for cue, (start, stop) in zip(builtins, track.BUILTINS):
            self.assertEqual(cue.at, track.bar(start))
            self.assertEqual(cue.hold, (stop - start) * track.BAR)

    def test_bass_returns_hit_out_of_darkness_and_only_peak_is_rainbow(self):
        hits = []
        for prev, cue in zip(self.cues, self.cues[1:]):
            if hasattr(cue, "bass_hit"):
                hits.append(cue.bass_hit)
                self.assertEqual(prev.kind, show.BLACKOUT)
                self.assertTrue(show.is_program(cue))
                self.assertEqual(cue.at, track.bar(cue.bass_hit))
                self.assertAlmostEqual(cue.at - prev.at, .99)
            colors = {s.channels.get("color") for s in getattr(cue, "scenes", [])}
            if colors.intersection({motion.OWN, motion.CYCLE}) or len(colors) > 3 or getattr(cue, "rainbow", False):
                self.assertTrue(track.bar(track.PEAK) <= cue.at < track.bar(track.PEAK + 4), cue.label)
        self.assertEqual(hits, list(track.DROPS))
        peak = next(i for i, c in enumerate(self.cues) if c.at == track.bar(track.PEAK))
        self.assertTrue(any(c.kind == show.FRAME and getattr(c, "rainbow", False)
                            for c in self.cues[peak + 1:peak + 4]))

    def test_credits_close_the_show_and_blackouts_are_short(self):
        artist, title, dark = self.cues[-3:]
        self.assertEqual(artist.text, track.ARTIST)
        self.assertEqual(title.text, track.TITLE.upper())
        self.assertGreaterEqual(title.send_start - artist.at, track.BAR)
        self.assertGreaterEqual(dark.send_start - title.at, 2.0)
        self.assertEqual(dark.kind, show.BLACKOUT)
        self.assertLess(dark.at, track.DURATION)
        for prev, cue in zip(self.cues, self.cues[1:]):
            if prev.kind == show.BLACKOUT:
                self.assertLessEqual(cue.at - prev.at, 1.0)
