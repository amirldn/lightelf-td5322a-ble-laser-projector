"""Checks on the single, the vocal pickups, illustration and command schedule."""
import asyncio
from pathlib import Path
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import not_like_us as song


class NotLikeUs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n):
        return next(c for c in self.built if abs(c.at - song.bar(n)) < .001)

    def test_single_and_bass_returns(self):
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (101, .011, 274.192))
        for n, t in [(3, 7.140), (13, 30.902), (31, 73.674), (69, 163.971), (91, 216.249), (95, 225.754)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)
        self.assertEqual(song.ARTIST, "Kendrick Lamar")
        self.assertEqual(song.AUDIO, "music/not-like-us.mp3")

    def test_private_input_never_supplies_unchecked_words(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(101))
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual([c.label for c in self.plain], [c.label for c in self.built])
        self.assertEqual([c.at for c in self.plain], [c.at for c in self.built])
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)},
                         {song.ARTIST.upper(), song.TITLE.upper()})

    def test_page_and_anchors_when_available(self):
        path = Path(__file__).resolve().parents[1] / "music/not-like-us-lyrics.txt"
        self.assertEqual(path, song.LYRICS_FILE)
        if not path.is_file():
            self.skipTest("private page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        self.assertEqual(len(rows), 101)
        self.assertTrue(all(slot.yours for slot in rows))
        for n in (73.5, 75.75, 76.75, 105, 106, 107.25, 108, 109, 110):
            word = song.token(rows, n)
            self.assertTrue(word)
            self.assertTrue(self.at(n).text == word)
            self.assertNotIn(word, self.at(n).label.upper())

    def test_six_half_bar_calls_per_hook(self):
        plates = []
        rows, _ = song.slots("")
        for start, line in [(31, 28), (69, 62)]:
            for delta in (0, 2):
                n = start + delta + .5
                self.assertEqual(rows[line - 1 + delta // 2].bar, n)
                self.assertEqual(self.at(n).text, song.TITLE.upper())
                self.assertIn("lowrider", self.at(n + .5).label)
                self.assertTrue(show.is_program(self.at(n + 1)))
                plates.append(self.at(n).points)
        self.assertEqual(len(set(map(str, plates))), 4)

    def test_end_of_story_then_credit_then_dark(self):
        self.assertIn("parked", self.at(111.25).label)
        self.assertEqual(self.at(112).text, song.ARTIST.upper())
        self.assertEqual(self.at(113.5).text, song.TITLE.upper())
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(self.built[-1].at, 273.278, delta=.001)

    def test_rims_and_dark_gaps(self):
        for n, offset, spokes in [(3, .5, 5), (13, .5, 7), (31, 2, 9), (69, 2, 12), (91, .75, 14), (95, .75, 18)]:
            cue = self.at(n)
            self.assertTrue(show.is_program(cue))  # first light on the beat, no early tracing
            self.assertEqual(self.at(n + offset).spokes, spokes)
            dark = self.built[self.built.index(cue) - 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(cue.at - dark.at, .97, places=3)
            self.assertTrue(self.built[self.built.index(cue) - 2].scenes)

    def test_spectrum_waits_for_dance(self):
        for c in self.built:
            if song.bar(95) <= c.at < song.bar(103):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(sc.channels.get("flow", 0) >= 128 for sc in c.scenes))
                self.assertLessEqual(len({sc.channels.get("color") for sc in c.scenes}), 3, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(95.75).points if p[2]}), 6)

    def test_variety_and_scale(self):
        looks = [getattr(c, "look", "") for c in self.built]
        logos = [name for name in looks if name.startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(set(logos)), len(logos))
        self.assertGreaterEqual(len({name for name in looks if name.startswith(("geo:", "haze:", "beam:"))}), 16)
        for n in (45, 99):
            c = self.at(n)
            self.assertTrue(c.look.startswith("prog:"))
            self.assertFalse(c.scenes[0].channels.get("size"))
            self.assertAlmostEqual(self.built[self.built.index(c) + 1].at - c.at, 2 * song.BAR)
        for n in range(17, 25):
            self.assertTrue(self.at(n).look.startswith("haze:"))
            self.assertTrue(self.at(n + .5).look.startswith("beam:"))
        self.assertEqual(song.HAZE_DROPS, (3,))
        self.assertEqual(self.at(8).look, "haze:searchlights")

    def test_new_pictures_and_public_fallback(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 50)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340)
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.built))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .10)

    def test_pacing_and_limits(self):
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 190)
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertGreaterEqual(c.at - prev.at, .48, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertTrue(any(c.cnf[6:]))
                    self.assertEqual(c.cnf[5], 0)
                    blank = 0
                    for point in c.points:
                        blank = 0 if point[2] else blank + 1
                        self.assertLess(blank, 12)
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)

    def test_simulated_command_clock(self):
        class Simulation:
            t = 0
            last = -1

            def now(self):
                return self.t

            async def sleep_until(self, t):
                self.t = max(t, self.t)

            async def send(self, command):
                self.t = max(self.last + show.COMMAND_GAP_SECONDS, self.t) + show.command_seconds(command)
                self.last = self.t

        clock, log = Simulation(), []
        asyncio.run(show.play(clock, self.built, clock, log.append))
        self.assertEqual(sum("landed +0.00s" in line or "landed -0.00s" in line for line in log), len(self.built))
        self.assertAlmostEqual(clock.t, song.bar(115))
