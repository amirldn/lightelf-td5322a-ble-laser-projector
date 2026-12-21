"""Forty measured entrances across nine scores, independent of private music and text."""

import unittest

from lightelf import art, show
from shows import motion, songs
from shows.tracks._leftfield import tokens


# Low-frequency attack times in the staged edits. Includes the early chase
# pickup and all three consecutive offbeat stabs before the dice settle.
ATTACKS = {
    "wanted": (16.935, 42.175, 73.405, 95.99),
    "dazzled": (13.595, 59.56, 68.065, 78.28, 102.11, 122.535),
    "kaisui-07950": (13.93, 55.665, 83.49, 166.965),
    "bluh-bluh-bluh": (36.91, 50.76, 81.225, 95.065, 125.53),
    "charli-365": (3.95, 47.39, 79.5, 155.005, 170.105),
    "u-could-be-mine": (32.74, 76.38, 112.745, 156.38),
    "freedom-2": (27.63, 55.07, 137.355),
    "bet-you-didnt-need": (43.55, 71.115, 86.22, 128.885, 130.665, 132.44),
    "international-man": (28.675, 71.66, 114.645),
}


class LeftfieldScores(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tracks = {slug: songs.load(slug) for slug in ATTACKS}
        cls.scores = {slug: m.cues("") for slug, m in cls.tracks.items()}

    def test_full_spread_after_black_at_each_attack(self):
        for slug, cues in self.scores.items():
            m = self.tracks[slug]
            hits = [i for i, cue in enumerate(cues) if hasattr(cue, "impact")]
            self.assertEqual(len(hits), len(ATTACKS[slug]))
            for i, expected in zip(hits, ATTACKS[slug]):
                with self.subTest(song=slug, time=expected):
                    hit = cues[i]
                    self.assertAlmostEqual(hit.at, expected, delta=.025)
                    self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                    self.assertTrue(show.is_program(hit))
                    # The projector plays slot 1 first.
                    first = hit.scenes[1]
                    self.assertEqual(first.channels["color"], motion.WHITE)
                    self.assertEqual(first.channels.get("size", 0), 0)
                    self.assertGreater(first.channels["rotate"], 128)
                    self.assertGreaterEqual(sum(hit.at <= c.at < hit.at + 4 * m.BAR for c in cues), 3)

    def test_art_and_end_cards_fit(self):
        self.assertEqual(len({m.MOTIF for m in self.tracks.values()}), len(self.tracks))
        for slug, cues in self.scores.items():
            m = self.tracks[slug]
            with self.subTest(song=slug):
                self.assertEqual(cues[-1].kind, show.BLACKOUT)
                self.assertAlmostEqual(cues[-1].at, m.DURATION - .18)
                self.assertEqual([c.text for c in cues if c.label.startswith("Credit")],
                                 [text for _, text in m.CREDITS])
                self.assertGreaterEqual(len(m.CREDITS), len(m.ARTIST.split(",")) + 1)
                self.assertGreaterEqual(len(set(key for _, key in m.LOOKS)), 8)
                self.assertGreaterEqual(len(set(key for _, key in m.KNOTS)), 4)
                holds = [(nxt.at - c.at) / m.BAR for c, nxt in zip(cues, cues[1:])
                         if c.label.startswith("prog:animation_")]
                self.assertGreaterEqual(len(holds), 2)
                self.assertTrue(all(1.99 <= bars <= 4 for bars in holds))
                self.assertGreaterEqual(sum(m.MOTIF in getattr(c, "names", ()) for c in cues), 3)
                for cue in cues:
                    self.assertLessEqual(len(cue.points or []), art.DRAW_POINT_BUDGET)
                    if cue.points and not m.bar(m.PEAK) <= cue.at < m.bar(m.PEAK + 8):
                        # National colours are fixed even before the rainbow peak.
                        limit = 3
                        if slug == "international-man" and hasattr(cue, "flags"):
                            limit = 5 if cue.flags == ("IN", "SO") else 4
                        self.assertLessEqual(len({p[2] for p in cue.points if p[2]}), limit)
                    if show.is_program(cue) and not cue.label.startswith("prog:animation_"):
                        self.assertTrue(motion.moves(cue.scenes))

    def test_missing_words_keep_their_drawing_and_second(self):
        for slug, m in self.tracks.items():
            with self.subTest(song=slug):
                voices = [c for c in m.cues("# ignored\nYonder") if getattr(c, "role", "")]
                self.assertEqual([(c.at, c.names[0]) for c in voices],
                                 [(t, name) for t, name, *_ in m.VOCALS])
                self.assertFalse(any(c.keyword for c in voices))

    def test_runtime_word_is_painted_but_not_logged(self):
        m = self.tracks["dazzled"]
        key, = tokens("Yonder")
        slot = ((m.VOCALS[0][0], "teardrop", 1, key),)
        cues = m._chart.build("Yonder", m.PICTURES, slot, m.TITLES, m.KNOTS,
                              m.BUILTINS, m.LOOKS, m.CREDITS)
        voice, = [c for c in cues if getattr(c, "role", "")]
        self.assertTrue(voice.keyword)
        self.assertNotIn("YONDER", voice.label.upper())

    def test_hook_return_and_timed_responses(self):
        radio = self.tracks["u-could-be-mine"]
        self.assertAlmostEqual(radio.bar(86) - radio.bar(42), 80)
        for slug, n in (("u-could-be-mine", 19.5), ("dazzled", 63.25),
                        ("dazzled", 74.75), ("international-man", 17.625)):
            at = self.tracks[slug].bar(n)
            cue, = [c for c in self.scores[slug] if c.at == at]
            self.assertTrue(show.is_program(cue))
            self.assertGreaterEqual(len(cue.scenes), 8)
