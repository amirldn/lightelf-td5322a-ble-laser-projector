"""Cinema show schedule, private-page selection and command clock."""

import asyncio
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, library, settings, songs

SLUG = Path(__file__).stem.removeprefix("test_").replace("_", "-")
song = songs.load(SLUG)


class LastScreening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.fallback = song.cues("")

    def at(self, bar):
        return next(c for c in self.built if abs(c.at - song.bar(bar)) < 0.001)

    def test_registration_and_palette(self):
        self.assertIn(SLUG, songs.BESPOKE)
        self.assertEqual(song.AUDIO, f"music/{SLUG}.mp3")
        self.assertIn("icon:theatre_marquee", library.LIBRARY)
        for k in range(4):
            self.assertLessEqual(art.frame_bounds(icons.icon("theatre_marquee", k, size=300)), 375)
        for c in self.built:
            if c.kind == show.FRAME:
                colors = {p[2] for p in c.points if p[2]}
                if song.bar(133) <= c.at < song.bar(135):
                    continue
                self.assertLessEqual(len(colors), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes))
        self.assertGreaterEqual(len({p[2] for p in self.at(133.65).points if p[2]}), 6)

    def test_missing_or_changed_page(self):
        self.assertEqual(song.selected(""), {})
        other = song.cues("one two three four\n" * 140)
        self.assertEqual([c.commands for c in self.fallback], [c.commands for c in other])
        self.assertEqual([(c.at, c.label) for c in self.built], [(c.at, c.label) for c in self.fallback])
        self.assertEqual(
            [c.text for c in self.fallback if getattr(c, "text", None)],
            [*song.ARTIST.upper().split(", "), song.TITLE.upper()],
        )
        self.assertEqual(song.LYRICS_FILE, Path(__file__).resolve().parents[1] / "music" / f"{SLUG}-lyrics.txt")
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            self.assertEqual(len(self.fallback), len(song.cues("")))

    def test_type_is_clear_of_art(self):
        if not song.LYRICS_FILE.exists():
            self.skipTest("private page absent")
        words = song.selected()
        self.assertEqual(len(words), 26)
        variants = {}
        for n, word in words.items():
            c = self.at(n)
            self.assertEqual(c.text, word)
            self.assertEqual(c.label, "billing / illustration")
            self.assertTrue(any(y > 40 for x, y, *_ in c.points))
            self.assertTrue(any(y < -40 for x, y, *_ in c.points))
            self.assertGreaterEqual(min(abs(y) for x, y, *_ in c.points), 40)
            after = self.built[self.built.index(c) + 1]
            end = after.send_start if after.kind == show.FRAME else after.at
            self.assertGreaterEqual(end - c.at, 0.70)
            bucket = variants.setdefault(word, set())
            self.assertNotIn(str(c.points), bucket)
            bucket.add(str(c.points))

    def test_impacts_and_animation(self):
        for n, time in [(5, 14.289), (42, 108.704), (122, 312.844), (133, 340.913)]:
            c = self.at(n)
            self.assertAlmostEqual(c.at, time, delta=0.001)
            self.assertTrue(show.is_program(c))
            prev = self.built[self.built.index(c) - 1]
            self.assertEqual(prev.kind, show.BLACKOUT)
            self.assertAlmostEqual(c.at - prev.at, 0.98)
            self.assertIn("canopy", self.at(n + 0.65).label)
        for n in (14, 50):
            c = self.at(n)
            self.assertTrue(c.look.startswith("prog:"))
            self.assertFalse(c.scenes[0].channels.get("size"))
            self.assertAlmostEqual(self.built[self.built.index(c) + 1].at - c.at, 2 * song.BAR)
        self.assertEqual(len({self.at(n).look for n in song.LOGOS}), 6)
        for n in range(69, 77):
            self.assertTrue(self.at(n).look.startswith("haze:"))
            self.assertTrue(show.is_program(self.at(n + 0.5)))
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)

    def test_schedule(self):
        for lyrics, cues in [(None, self.built), ("", self.fallback)]:
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, 0.1)
                self.assertGreaterEqual(c.at - prev.at, 0.48)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertEqual(c.cnf[5], 0)
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)

    def test_simulated_clock(self):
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
