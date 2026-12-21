"""Anymore's route, vocal timing and projector budget, without needing private files."""

import unittest

from lightelf import art, show
from shows import motion, songs
from shows.tracks import anymore as song


def _page():
    # Only the four intended selections resolve to WEATHER. The other tokens
    # identify their own line and column so a stray selection is conspicuous.
    lines = [[f"slot{i}x{j}" for j in range(12)] for i in range(35)]
    for line in (0, 2, 14, 32):
        lines[line][2] = "weather"
    return "# local metadata\n\n" + "\n".join(" ".join(line) for line in lines)


class Anymore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sung = song.cues(_page())
        cls.silent = song.cues("")

    def test_story_is_scheduled_with_and_without_a_page(self):
        self.assertIs(songs.load("anymore"), song)
        self.assertEqual(len(self.sung), len(self.silent))
        for cues in (self.sung, self.silent):
            self.assertGreaterEqual(len(cues), 120)
            self.assertGreaterEqual(min(c.slack for c in cues[1:]), .10)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340)
                    self.assertFalse(cue.cnf and cue.cnf[5], cue.label)
                elif show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20)
            self.assertEqual([q.text for q in cues if getattr(q, "role", "") == "credit"], list(song.CREDITS))
            self.assertEqual(cues[-1].kind, show.BLACKOUT)
            self.assertLess(cues[-1].at, song.DURATION - .5)

    def test_runtime_words_follow_the_page_and_stay_off_the_labels(self):
        words = [q for q in self.sung if getattr(q, "role", "") == "voice"]
        self.assertEqual(len(words), 34)
        self.assertEqual([q.lands[0][0] for q in words], list(song.VOCALS))
        self.assertFalse(any(getattr(q, "role", "") == "voice" for q in self.silent))
        for cue in words:
            self.assertNotIn(cue.text, cue.label.upper())
        self.assertNotIn("WEATHER", song.slot_report(_page(), words=False))
        # Neither of the two repeated lines should select its first word.
        self.assertFalse(any(q.text in ("SLOT14X0", "SLOT32X0") for q in words))

    def test_cloud_lettering_is_complete_inside_the_contour_on_the_vowel(self):
        expected = (14.24, 20.32, 63.82, 124.58)
        indices = [i for i, q in enumerate(self.sung) if hasattr(q, "cloud")]
        self.assertEqual(len(indices), len(expected))
        for i, onset in zip(indices, expected):
            cue, after = self.sung[i:i+2]
            self.assertEqual(cue.text, "WEATHER")
            self.assertAlmostEqual(cue.at, onset)
            self.assertEqual(cue.lands, [(onset, len(cue.points)-1, "whole")])
            self.assertGreaterEqual(after.send_start - cue.at, .5)
            self.assertGreaterEqual((after.at if show.is_program(after) else after.send_start) - cue.at, .75)
            self.assertEqual(cue.points[:cue.caption_start][-len(song.cloud(cue.cloud)):], song.cloud(cue.cloud))
            letters = cue.points[cue.caption_start:]
            self.assertGreaterEqual(len(letters), 45)
            self.assertTrue(all(abs(x) <= 255 and 40 < y < 190 for x, y, *_ in letters))
            self.assertGreater(max(p[0] for p in letters) - min(p[0] for p in letters), 480)
            self.assertFalse(cue.cnf)

    def test_a_different_first_light_at_each_kick_and_its_rhythmic_answer(self):
        attacks = ((12.160, motion.FAN5), (24.315, motion.SHARDS),
                   (48.616, motion.WEDGES), (121.527, motion.STAR12))
        for cues in (self.sung, self.silent):
            hits = [i for i, q in enumerate(cues) if getattr(q, "role", "") == "impact"]
            self.assertEqual(len(hits), len(attacks))
            for i, (onset, shape) in zip(hits, attacks):
                dark, hit, answer = cues[i-1:i+2]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreater(hit.at-dark.at, 1)
                self.assertEqual(hit.at, onset)
                self.assertTrue(show.is_program(hit) and show.is_program(answer))
                self.assertEqual(hit.scenes[1].picture, shape)
                self.assertFalse(hit.scenes[1].channels.keys() & {"zoom", "size", "draw", "hflip", "vflip"})
                self.assertGreaterEqual(len(hit.scenes), 6)
                self.assertAlmostEqual(answer.at-hit.at, 2*song.BEAT)
                self.assertNotEqual(hit.scenes, answer.scenes)

    def test_the_quiet_return_gets_an_empty_bench_instead_of_another_drop(self):
        seat = next(q for q in self.silent if q.label == "the place beside her")
        self.assertAlmostEqual(seat.at, 109.37)
        self.assertEqual(seat.kind, show.FRAME)
        self.assertNotIn(72, song.DROPS)
        self.assertNotEqual(song.shelter(pair=True), song.shelter(empty=True))
        self.assertNotEqual(song.ticket(), song.ticket(split=True))

    def test_haze_street_then_sunrise_and_two_native_animations(self):
        looks = {q.look: q.at for q in self.sung if hasattr(q, "look")}
        self.assertGreaterEqual(sum(k.startswith("logo:") for k in looks), 4)
        self.assertGreaterEqual(looks["logo:knot_rainbow"], song.bar(song.PEAK))
        self.assertGreaterEqual(sum(k.startswith("prog:") for k in looks), 2)
        self.assertTrue(all(q.kind != show.FRAME or q.label.startswith("haze:")
                            for q in self.sung if q.at < song.bar(8)))
