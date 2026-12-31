"""Energy (Skepta, Wizkid): the grid, the page, the drum-cut push, the field that grows, the returns, the one rainbow, the schedule."""
import asyncio
import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import energy_stay_far_away as song


class Energy(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n, beat)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Energy (Stay Far Away)", "Skepta, Wizkid", "music/energy-stay-far-away.mp3"))
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (102.0, 1.290, 199.521))
        for n, t in [(12, 29.525), (28, 67.172), (44, 104.819), (68, 161.290), (76, 180.114), (80, 189.525)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_page_changes_words_and_nothing_else(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(63))
        self.assertNotIn("zkq", song.slot_report(noise, words=False))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual([(c.at, c.label) for c in self.plain], [(c.at, c.label) for c in self.built])
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)},
                         {"ENERGY", "STAY FAR AWAY", "SKEPTA", "WIZKID", song.TITLE.upper()})

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        rows, notes = song.slots()
        self.assertEqual((len(rows), notes), (63, []))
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
        title = {"energy", "stay", "far", "away"}
        runs = lambda w: {r for r in zip(w, w[1:], w[2:], w[3:]) if set(r) - title}
        page = runs(words(song.LYRICS_FILE.read_text().partition("\n")[2]))
        for path in (Path(song.__file__), Path(__file__)):
            self.assertFalse(page & runs(words(path.read_text())), path.name)

    def test_no_borrowed_word_stands_in_the_source(self):
        """The words are kept as digests, so no name, label or comment may give them away."""
        digests = {d for _, _, d in song.WORDS.values()}
        found = {w for w in re.findall("[a-z0-9]+", Path(song.__file__).read_text().lower())
                 if hashlib.sha256(w.encode()).hexdigest()[:12] in digests}
        self.assertEqual(len(found), 0, "a borrowed word is written out")

    def test_every_line_has_a_picture_or_the_projectors_own_animation(self):
        """A verse line lives in one bar: something of ours lands between its first word and just after its rhyme."""
        for first, lines in ((8, 16), (32, 11), (52, 16)):
            for n in range(first, first + lines):
                if any(b <= n < b + 2 for b in song.BUILTINS):
                    continue
                inside = [c for c in self.built if song.bar(n) - .01 <= c.at < song.bar(n + 1) - .01 and getattr(c, "picture", False)]
                self.assertTrue(inside, n)

    def test_title_line_lands_with_its_words(self):
        for c in song.CHORUSES:
            energy = [q for q in self.built if getattr(q, "text", None) == "ENERGY" and song.bar(c + 4) - .01 <= q.at < song.bar(c + 5)]
            self.assertEqual(len(energy), 1)
            self.assertEqual(self.at(c + 5, 2).text, "STAY FAR AWAY")
        plates = [str(c.points) for c in self.built if getattr(c, "text", None) in ("ENERGY", "STAY FAR AWAY")]
        self.assertEqual(len(plates), 6)
        self.assertEqual(len(set(plates)), 6)

    def test_the_field_gains_rings(self):
        fields = [(c.at, c.rings) for c in self.built if getattr(c, "rings", 0)]
        self.assertEqual([n for _, n in fields], [1, 3, 5])
        self.assertAlmostEqual(fields[-1][0], song.bar(74, 1.5), places=3)

    def test_push_is_cut_on_the_drums(self):
        lengths = [s.seconds for s in song.in_drum_time(song.push(song.LIME, 0))]
        lengths = lengths[1:] + lengths[:1]
        true = out = 0
        for steps, length in zip(song.DRUMS, lengths):
            true, out = true + steps * song.BEAT / 4, out + length
            self.assertAlmostEqual(out, true, delta=.051)
        self.assertAlmostEqual(out, song.BAR, delta=.06)

    def test_drops_come_whole_out_of_the_dark(self):
        for n in song.DROPS:
            cue = self.at(n)
            dark = self.built[self.built.index(cue) - 1]
            self.assertTrue(show.is_program(cue), n)
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(cue.at - dark.at, song.BLACKOUT, places=3)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(self.built[-1].at, song.bar(82), places=3)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_every_colour_only_at_the_peak(self):
        red = art.COLORS["red"]
        for c in self.built:
            peak = song.bar(song.PEAK) - .01 <= c.at < song.bar(song.PEAK_END) - .01
            if peak or str(getattr(c, "look", "")).startswith("prog:"):
                continue
            if c.kind == show.FRAME:
                used = {p[2] for p in c.points if p[2]}
                self.assertLessEqual(len(used), 3, c.label)
                self.assertNotIn(red, used, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.channels.get("color") is not None}), 3, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(74, 1.5).points if p[2]}), 6)

    def test_eight_bars_of_haze_without_a_picture(self):
        first, last = song.HAZE_SECTION
        inside = [c for c in self.built if song.bar(first) - .01 <= c.at < song.bar(last) - .01 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(last - first, 8)
        self.assertGreaterEqual(len(inside), 9)
        self.assertTrue(all(c.look.startswith(("haze:", "own:")) for c in inside))
        self.assertEqual(song.HAZE_RETURNS, (28, 36, 52))
        for n, beat in ((29, 0), (36, .75), (52, .75)):
            self.assertTrue(self.at(n, beat).look.startswith("haze:"))

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.built]
        logos = [n for n in looks if n.startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(logos), len(set(logos)))
        self.assertEqual({n for n in looks if n.startswith("prog:")}, set(song.BUILTINS.values()))
        self.assertGreaterEqual(len({n for n in looks if n.startswith(("haze:", "beam:", "geo:", "own:"))}), 16)
        for a, b in zip(self.built, self.built[1:]):
            self.assertNotEqual(a.commands, b.commands, b.label)

    def test_words_never_turn_over(self):
        for cue in self.built + self.plain:
            if cue.kind == show.FRAME and getattr(cue, "text", None):
                self.assertEqual(list(cue.cnf[5:11]), [0] * 6, cue.label)
                self.assertTrue(90 <= cue.cnf[11] <= 140, cue.label)

    def test_pictures(self):
        for name, made in song.MINE.items():
            self.assertIs(icons.ICONS[name], made)
            self.assertIn(name, icons.FACTS)
            for k in range(made.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=280)), 340, name)

    def test_schedule_and_limits(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        for lyrics, cues in ((None, self.built), ("", self.plain), ("", public)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 150)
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
