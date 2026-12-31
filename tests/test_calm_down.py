"""Calm Down (Rema): the grid, the page, the 3-3-2 sway, the returns, the one rainbow and the command schedule."""
import asyncio
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import calm_down as song


class CalmDown(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n, beat)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Calm Down", "Rema", "music/calm-down.mp3"))
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (107.0, .015, 219.813))
        for n, t in [(8, 17.959), (16, 35.903), (48, 107.679), (58, 130.109), (80, 179.454), (96, 215.342)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_page_changes_words_and_nothing_else(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(53))
        self.assertNotIn("zkq", song.slot_report(noise, words=False))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual([(c.at, c.label) for c in self.plain], [(c.at, c.label) for c in self.built])
        said = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(said, {"CALM", "DOWN", "CALM DOWN", "REMA"})

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        rows, notes = song.slots()
        self.assertEqual((len(rows), notes), (53, []))
        self.assertEqual([r.bar for r in rows], sorted(r.bar for r in rows))
        for n in song.WORDS:
            word = song.token(rows, n)
            self.assertTrue(word, n)
            cue = next(c for c in self.built if n <= (c.at - song.BAR0) / song.BAR < n + 1 and getattr(c, "word", False))
            self.assertEqual(cue.text, word)

    def test_no_line_of_the_page_in_the_source(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        words = lambda text: re.findall(r"[a-z']+", text.lower())
        runs = lambda w: {r for r in zip(w, w[1:], w[2:], w[3:]) if set(r) - {"calm", "down", "rema"}}
        page = runs(words(song.LYRICS_FILE.read_text()))
        for path in (Path(song.__file__), Path(__file__)):
            self.assertFalse(page & runs(words(path.read_text())), path.name)

    def test_the_title_word_leads_every_chorus(self):
        plates = []
        for first in song.CHORUSES:
            for beat, word in ((0, "CALM"), (2, "DOWN")):
                cue = self.at(first, beat)
                self.assertEqual(cue.text, word)
                plates.append(str(cue.points))
            for n, beat, what in [(1, 3.5, "shackle"), (2, 1.5, "shackle"), (3, 3.5, "bottle"), (4, 2, "orange"), (5, 3, "fan"), (6, 3, "palm")]:
                self.assertIn(what, self.at(first + n, beat).label)
        self.assertEqual(len(set(plates)), 6)

    def test_sway_keeps_the_rims_three_three_two(self):
        cue = self.at(51)
        lengths = [round(10 * s.seconds) for s in cue.scenes[1:] + cue.scenes[:1]]
        self.assertEqual(len(lengths), 6)
        self.assertGreater(min(lengths[0], lengths[1], lengths[3], lengths[4]), max(lengths[2], lengths[5]))
        self.assertAlmostEqual(sum(lengths) / 10, song.BAR, delta=.06)

    def test_returns_come_whole_out_of_the_dark(self):
        for n in song.DROPS:
            cue = self.at(n)
            dark = self.built[self.built.index(cue) - 1]
            self.assertTrue(show.is_program(cue), n)
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(cue.at - dark.at, song.BLACKOUT, places=3)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(self.built[-1].at, song.bar(96), places=3)

    def test_every_colour_only_at_the_peak(self):
        for c in self.built:
            peak = song.bar(song.PEAK) - .01 <= c.at < song.bar(song.PEAK_END) - .01
            if peak or str(getattr(c, "look", "")).startswith("prog:"):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.channels.get("color") is not None}), 3, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(80, 2).points if p[2]}), 5)

    def test_nine_bars_of_haze_without_a_picture(self):
        first, last = song.HAZE_SECTION
        inside = [c for c in self.built if song.bar(first) - .01 <= c.at < song.bar(last) - .01]
        self.assertGreaterEqual(last - first, 8)
        self.assertGreaterEqual(len(inside), 14)
        self.assertFalse([c.label for c in inside if getattr(c, "picture", False) and not c.look.startswith("haze:")])

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.built]
        logos = [n for n in looks if n.startswith("logo:") or n == "own:petal_crown"]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(logos), len(set(logos)))
        self.assertEqual({n for n in looks if n.startswith("prog:")}, set(song.BUILTINS.values()))
        self.assertGreaterEqual(len({n for n in looks if n.startswith(("haze:", "beam:", "geo:", "own:"))}), 16)
        for a, b in zip(self.built, self.built[1:]):
            self.assertNotEqual(a.commands, b.commands, b.label)

    def test_pictures(self):
        for name, made in song.MINE.items():
            self.assertIs(icons.ICONS[name], made)
            self.assertIn(name, icons.FACTS)
            for k in range(made.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_schedule_and_limits(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        for lyrics, cues in ((None, self.built), ("", self.plain), ("", public)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 165)
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertGreaterEqual(c.at - prev.at, .48, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)
                elif show.is_program(c) and c.scenes:
                    self.assertLessEqual(len(c.scenes), 20)

    def test_simulated_clock(self):
        class Wire:
            t, last = 0, -1

            def now(self):
                return self.t

            async def sleep_until(self, t):
                self.t = max(t, self.t)

            async def send(self, command):
                self.t = max(self.last + show.COMMAND_GAP_SECONDS, self.t) + show.command_seconds(command)
                self.last = self.t

        wire, log = Wire(), []
        asyncio.run(show.play(wire, self.built, wire, log.append))
        self.assertEqual(sum("landed +0.00s" in line or "landed -0.00s" in line for line in log), len(self.built))
        self.assertAlmostEqual(wire.t, song.bar(96), places=3)


if __name__ == "__main__":
    unittest.main()
