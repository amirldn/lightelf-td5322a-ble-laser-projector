"""Love Me Not: the grid, the page, twelve petals, the five strokes, the drops, the one rainbow and the command schedule."""
import asyncio
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import love_me_not as song


class LoveMeNot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n, beat)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Love Me Not", "Skepta, Cheb Rabi, B Live", "music/love-me-not.mp3"))
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (135.0, .21, 203.76))
        for n, t in [(8, 14.432), (16, 28.654), (40, 71.321), (80, 142.432), (88, 156.654), (112, 199.321)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_page_changes_words_and_nothing_else(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(79))
        self.assertNotIn("zkq", song.slot_report(noise, words=False))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual([c.at for c in self.plain], [c.at for c in self.built])
        said = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(said, {"LOVE ME", "NOT", "SKEPTA", "CHEB RABI", "B LIVE"})

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        rows, notes = song.slots()
        self.assertEqual((len(rows), notes), (79, []))
        self.assertEqual([r.bar for r in rows], sorted(r.bar for r in rows))
        for n in song.WORDS:
            word = song.token(rows, n)
            self.assertTrue(word, n)
            cue = next(c for c in self.built if n <= (c.at - song.BAR0) / song.BAR + 1e-6 < n + 1 and getattr(c, "word", False))
            self.assertEqual(cue.text, word)

    def test_no_line_of_the_page_in_the_source(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        words = lambda text: re.findall(r"[a-z']+", text.lower())
        ours = set(words(f"{song.TITLE} {song.ARTIST}"))
        runs = lambda w: {r for r in zip(w, w[1:], w[2:], w[3:]) if set(r) - ours}
        page = runs(words(song.LYRICS_FILE.read_text()))
        for path in (Path(song.__file__), Path(__file__)):
            self.assertFalse(page & runs(words(path.read_text())), path.name)

    def test_twelve_petals_fall_one_at_a_time_and_the_last_is_not(self):
        self.assertEqual(list(song.FALLS), sorted(song.FALLS))
        self.assertEqual(list(song.FALLS.values()), list(range(11, -1, -1)))
        shown = [(c.left, c.at) for c in self.plain if hasattr(c, "left")]
        self.assertEqual([left for left, _ in shown], list(song.FALLS.values()))
        for (_, t), n in zip(shown, song.FALLS):
            self.assertTrue(song.bar(n) - .001 <= t < song.bar(n + 1), n)
        answers = [c.text for c in self.plain if hasattr(c, "left") and c.text]
        self.assertEqual(answers, ["LOVE ME", "NOT"] * 4)
        faces = [str(c.points) for c in self.plain if getattr(c, "text", None) in ("LOVE ME", "NOT")]
        self.assertEqual(len(faces), len(set(faces)))
        for left in range(1, 13):
            self.assertEqual(len(song.petals(left)), 4 * left + 1)

    def test_patterns_change_on_the_five_strokes(self):
        self.assertEqual(song.strokes(0, 4), [0, .75, 1.5, 2.25, 3, 4])
        self.assertEqual(song.strokes(1.5, 2.5), [1.5, 2.25, 3, 4])
        cue = self.at(41)
        lengths = [s.seconds for s in cue.scenes[1:] + cue.scenes[:1]]
        t = 0
        for length, beat in zip(lengths, (.75, 1.5, 2.25, 3, 4)):
            t += length
            self.assertAlmostEqual(t, beat * song.BEAT, delta=.051)

    def test_drops_come_whole_out_of_the_dark(self):
        for n in song.DROPS:
            cue = self.at(n)
            before = self.built[self.built.index(cue) - 1]
            self.assertTrue(show.is_program(cue), n)
            if n == 80:                                                      # the line before it is sung up to the bar
                self.assertEqual(before.scenes[0].channels, song.m.OFF[2])
                self.assertGreaterEqual(before.scenes[0].seconds, .3)
            else:
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertAlmostEqual(cue.at - before.at, song.BLACKOUT, places=3)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION - 1)

    def test_every_colour_only_at_the_peak(self):
        for c in self.built:
            peak = song.bar(song.PEAK) - .01 <= c.at < song.bar(song.PEAK_END) - .01
            if peak or str(getattr(c, "look", "")).startswith("prog:"):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual({p[2] for p in c.points if p[2]}, {art.COLORS[n] for n in song.DAISY}, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) for s in c.scenes), c.label)
                self.assertLessEqual({s.channels.get("color", 0) for s in c.scenes}, {song.m.WHITE, song.m.GOLD, song.m.CYAN}, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(80, 2.25).points if p[2]}), 5)

    def test_eight_bars_of_haze_without_a_picture(self):
        first, last = song.HAZE_SECTION
        inside = [c for c in self.built if song.bar(first) - .01 <= c.at < song.bar(last) - .01]
        self.assertGreaterEqual(last - first, 8)
        self.assertGreaterEqual(len(inside), 14)
        self.assertGreaterEqual(len({c.look for c in inside if c.look.startswith("haze:")}), 7)
        self.assertFalse([c.label for c in inside if getattr(c, "picture", False) and not c.look.startswith("haze:")])

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.built]
        logos = [n for n in looks if n.startswith("logo:") or n == "own:tile_badge"]
        self.assertGreaterEqual(len(set(logos)), 5)
        self.assertEqual(len(logos), len(set(logos)))
        self.assertEqual({n for n in looks if n.startswith("prog:")}, set(song.BUILTINS.values()))
        self.assertGreaterEqual(len({n for n in looks if n.startswith(("haze:", "own:"))}), 16)
        for a, b in zip(self.built, self.built[1:]):
            self.assertNotEqual(a.commands, b.commands, b.label)

    def test_pictures(self):
        for name, made in song.MINE.items():
            self.assertIs(icons.ICONS[name], made)
            self.assertIn(name, icons.FACTS)
            for k in range(made.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_words_never_turn_over(self):
        lettered = [c for c in self.built if getattr(c, "text", None) and c.cnf]
        self.assertGreater(len(lettered), 10)
        for cue in lettered:
            self.assertFalse(any(cue.cnf[6:9]), cue.label)

    def test_schedule_and_limits(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        for lyrics, cues in ((None, self.built), ("", self.plain), ("", public)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 180)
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


if __name__ == "__main__":
    unittest.main()
