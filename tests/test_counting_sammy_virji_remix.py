"""Counting on the local 134 BPM cut, without audio, Bluetooth or a player app."""

import asyncio
import unittest

from lightelf import music, show
from lightelf.live import LiveRunner, SimLink, VirtualClock
from lightelf.spotify import FakePlayer
from shows.tracks import counting_sammy_virji_remix as track
from tests.stub_plan import StubPlan


class Counting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cues = show.build(track.cues(""))

    def test_all_calls_and_cut_up_repeats(self):
        marks = []
        for n in (*range(0, 72, 4), *range(88, 120, 4)):
            marks.extend((track.bar(n, i), str(i + 1)) for i in range(4))
            if n in (16, 24, 32, 64, 88, 96, 112):
                marks.extend((track.bar(n, i), value) for i, value in zip((10, 11, 14, 15), "3434"))
            if n in (40, 48, 104):
                marks.append((track.bar(n, 11.5), "4"))
        voices = [c for c in self.cues if c.label.startswith("Voice")]
        self.assertEqual([(c.at, c.text) for c in voices], marks)
        for a, b in zip(voices, voices[1:]):
            self.assertFalse(a.cnf and a.cnf[5])
            if b.at - a.at < .45:
                self.assertLessEqual(len(b.points), 6)
                self.assertGreaterEqual(b.slack, show.MIN_SLACK_SECONDS)

    def test_only_spoken_digits_and_matching_four_resolves(self):
        pictures = set()
        for c in self.cues:
            if c.kind != show.FRAME or c.label.startswith("Bill"):
                continue
            self.assertIn(c.text, ("1", "2", "3", "4"))
            self.assertFalse(track.bar(72) <= c.at < track.bar(88))
            if c.role == "resolve":
                self.assertEqual(c.text, "4")
                self.assertEqual(last.text, "4")
                self.assertAlmostEqual(c.at - last.at, 2 * track.GRID.beat)
            else:
                self.assertTrue(c.label.startswith("Voice"))
                last = c
            pictures.update(c.names)
        self.assertEqual(pictures, set(track.PICTURES))

    def test_key_and_bead_count_match_the_digit(self):
        for k in range(4):
            parts = track.calculator(k)
            keys = [key for key, (ink, _) in zip("789456123", parts[2:11]) if ink]
            self.assertEqual(keys, [str(k + 1)])
            self.assertEqual(parts[11:], track._digit(k + 1, .5, 51))
            beads = track.beat_abacus(k)[2:]
            self.assertEqual(sum(ink for ink, _ in beads), k + 1)
            self.assertTrue(all((path[1][0] < 0) == bool(ink) for ink, path in beads))

    def test_simulated_song_runner_delivers_every_key_and_hit(self):
        # The track starts immediately. With no audio buffer Spotify can
        # report playback too late for the first one. Never delay the two.
        for latency in (0.0, 0.5):
            with self.subTest(latency=latency):
                self.check_playback(latency)

    def check_playback(self, latency):
        start = -7200.0
        clock = VirtualClock(start - 4)
        link = SimLink(clock, connect_seconds=0.0)
        song = music.SongShow("counting-sammy-virji-remix", track.TITLE, self.cues, track.where)
        player = FakePlayer(clock, [(start, "play", song.name, track.TITLE, track.ARTIST, track.DURATION, 0.0)])
        layer = music.MusicLayer(player, lambda _: song, latency=latency, log=lambda _: None)
        runner = LiveRunner(StubPlan(seed=3), clock, link, music=layer,
                            end=start + latency + track.DURATION + 1, log=lambda _: None)
        asyncio.run(runner.run())
        sent = [e for e in runner.timeline if e.source == "song" and (latency or e.cue.at > track.bar(0))]
        self.assertEqual([e.cue.at for e in sent], [c.at for c in self.cues if latency or c.at > track.bar(0)])
        self.assertLess(max(abs(e.t - start - latency - e.cue.at) for e in sent), 0.02)
