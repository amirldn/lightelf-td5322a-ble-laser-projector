"""Nine club edits. Portable checks need neither local audio nor private lyric sheets."""

import unittest

from lightelf import show
from shows import icons, motion, songs

ATTACKS = {
    "counting-sammy-virji-remix": (24, 40, 71.9375),
    "i-dont-care": (32, 128, 176),
    "fumble": (24, 32, 64, 84, 90),
    "feisty-oppidan-remix": (12, 20, 36, 59.8125, 68),
    "never-b-mine": (32, 50, 64, 112, 130),
    "wouldnt-believe": (32, 72, 102),
    "push": (18, 26, 42, 50, 62, 82, 90, 98),
    "miss-you-southstar": (32, 80, 96),
    "wildfire": (28, 40, 66),
}
UNTITLED_SAMPLES = {"counting-sammy-virji-remix", "wouldnt-believe"}
PAGE = "[Verse]\n" + "Glow glow glow glow glow glow glow glow glow\n" * 100


class ClubScores(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tracks = {slug: songs.load(slug) for slug in ATTACKS}
        cls.versions = {(slug, text): show.build(show.chain(m.cues(text)))
                        for slug, m in cls.tracks.items() for text in ("", PAGE)}

    def test_every_attack_opens_from_dark_and_answers_on_the_half_bar(self):
        for (slug, _), cues in self.versions.items():
            m = self.tracks[slug]
            self.assertEqual(m.DROPS, ATTACKS[slug])
            for n in m.DROPS:
                with self.subTest(song=slug, bar=n):
                    i = next(i for i, c in enumerate(cues) if c.at == m.bar(n))
                    dark, hit, answer = cues[i - 1:i + 2]
                    self.assertEqual(dark.kind, show.BLACKOUT)
                    self.assertAlmostEqual(hit.at - dark.at, 1.0)
                    if slug == "counting-sammy-virji-remix" and n in (24, 40):
                        # The voice takes these drops. The third is instrumental.
                        self.assertEqual([(c.at, c.text) for c in cues[i:i+4]],
                                         [(m.bar(n, beat), str(beat + 1)) for beat in range(4)])
                        continue
                    self.assertTrue(show.is_program(hit) and show.is_program(answer))
                    self.assertEqual(hit.scenes[1].channels["size"], 0)
                    self.assertEqual(hit.scenes[1].channels.get("flow", 0) >= 128, n == m.PEAK)
                    self.assertAlmostEqual(answer.at, m.bar(n, 2))
                    self.assertGreaterEqual(sum(hit.at <= c.at < m.bar(n + 4) for c in cues), 3)

    def test_credits_motion_and_ending_fit_both_versions(self):
        for (slug, _), cues in self.versions.items():
            m = self.tracks[slug]
            with self.subTest(song=slug):
                self.assertEqual(cues[-1].kind, show.BLACKOUT)
                self.assertLessEqual(cues[-1].at, m.DURATION)
                self.assertGreaterEqual(cues[0].at, 0)
                self.assertTrue(all(len(c.points or []) <= 160 for c in cues))
                self.assertTrue(all(motion.moves(c.scenes) for c in cues if show.is_program(c)))
                self.assertEqual([(c.at, c.text) for c in cues if c.label.startswith("Bill")],
                                 [(m.bar(n), text) for n, text in m.CARDS])
                self.assertGreaterEqual(sum(m.MOTIF in getattr(c, "names", ()) for c in cues), 4)

    def test_distinct_four_step_drawings(self):
        self.assertEqual(len({m.MOTIF for m in self.tracks.values()}), len(ATTACKS))
        for m in self.tracks.values():
            frames = [icons.icon(m.MOTIF, k) for k in range(4)]
            self.assertEqual(len({str(frame) for frame in frames}), 4)
            self.assertTrue(all(len(frame) <= 70 for frame in frames))

    def test_private_words_are_on_authored_marks_and_absent_from_labels(self):
        for slug, m in self.tracks.items():
            with self.subTest(song=slug):
                cues = self.versions[slug, PAGE]
                voices = [c for c in cues if c.label.startswith("Voice")]
                self.assertGreater(len(voices), len(m.VOICE) / 2)
                for c in voices:
                    self.assertEqual(c.at, m.VOICE[int(c.role.split()[1]) - 1][0])
                self.assertEqual(any(c.text == "GLOW" for c in voices), slug not in UNTITLED_SAMPLES)
                self.assertNotIn("GLOW", m.slot_report(PAGE, words=False).upper())
                self.assertTrue(all("GLOW" not in c.label.upper() for c in cues))

    def test_shutter_interleaves_the_four_calls(self):
        cues = self.versions["feisty-oppidan-remix", PAGE]
        for k in range(31, 35):
            i = next(i for i, c in enumerate(cues) if getattr(c, "role", "") == f"Voice {k}")
            self.assertEqual(cues[i].text, "GLOW")
            self.assertTrue(show.is_program(cues[i + 1]))
