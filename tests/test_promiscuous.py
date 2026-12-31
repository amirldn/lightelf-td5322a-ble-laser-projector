"""Promiscuous: the grid, the two halves of the court, the net coming down, the drops, the words, and the wire."""
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import promiscuous as song


def colours(cue) -> set:
    return {p[2] for p in cue.points if p[2]}


class Promiscuous(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0.0, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n, beat)) < 1e-3)

    def test_grid_and_identity(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Promiscuous", "Nelly Furtado, Timbaland"))
        self.assertEqual((song.AUDIO, song.DURATION, song.BPM), ("music/promiscuous.mp3", 242.293, 114.301))
        for n, t in ((1, 2.140), (17, 35.735), (49, 102.926), (81, 170.117), (89, 186.914), (97, 203.712), (113, 237.307)):
            self.assertAlmostEqual(song.bar(n), t, delta=0.002)

    def test_every_drop_is_a_flash_on_the_bar_line_out_of_the_dark(self):
        self.assertEqual(song.DROPS, (17, 49, 81, 89))
        for cues in (self.built, self.plain):
            for n in song.DROPS:
                hit = self.at(n, cues=cues)
                before = cues[cues.index(hit) - 1]
                self.assertTrue(show.is_program(hit))
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertAlmostEqual(hit.at - before.at, song.BLACKOUT, places=3)

    def test_the_rainbow_waits_for_the_peak(self):
        for c in self.built:
            if song.bar(song.PEAK) - 1e-3 <= c.at < song.bar(song.PEAK_END):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif show.is_program(c) and getattr(c, "scenes", None) and not str(getattr(c, "look", "")).startswith("prog:"):
                self.assertFalse(any(sc.channels.get("flow", 0) >= 128 for sc in c.scenes), c.label)
                self.assertLessEqual(len({sc.channels.get("color") for sc in c.scenes if sc.group != "dots"}), 3, c.label)
        self.assertGreaterEqual(len(colours(self.at(89, 3))), 6)

    def test_each_player_keeps_to_their_own_half_while_the_net_is_up(self):
        seen = {song.HER: 0, song.HIM: 0}
        for c in self.built:
            who = getattr(c, "who", None)
            if not who or not str(getattr(c, "look", "icon:")).startswith("icon:"):
                continue
            seen[who] += 1
            self.assertLess(c.at, song.bar(81))
            colour = art.COLORS[song.HUES[who][0]]
            lit = [p[0] * song.SIDE[who] for p in c.points if p[2] == colour]
            if lit:
                self.assertGreater(min(lit), 0, c.label)
            self.assertFalse({i for i in (6, 8, 9) if c.cnf[i]}, c.label)        # nothing that would carry it over the net
        self.assertGreater(min(seen.values()), 40)

    def test_the_net_only_ever_comes_down(self):
        heights = [song.net_height(n) for n in range(0, 114)]
        self.assertEqual(heights, sorted(heights, reverse=True))
        self.assertGreater(heights[0], 0.9)
        self.assertEqual(song.net(81), [])
        for n in range(81, 97):
            self.assertEqual(song.net_height(n), 0)

    def test_pictures_land_on_the_line_that_calls_for_them(self):
        lines = {}
        for c in self.plain:
            role = getattr(c, "role", None)
            if role and role.startswith("line"):
                lines.setdefault(int(role.split()[1]), []).append(c.at)
        starts = [song.bar(n, b) for n, b in song.LINES]
        self.assertEqual(starts, sorted(starts))
        # The riser stands for line 18's start and for line 68; the map of the world for line 45's.
        for i, start in enumerate(starts):
            self.assertIn(i, lines)
            self.assertGreater(min(lines[i]) - start, -0.12, i)
            self.assertLess(min(lines[i]) - start, 3.2 if i in (18, 45, 68) else 1.4, i)

    def test_pictures_outnumber_words(self):
        frames = [c for c in self.built if c.kind == show.FRAME]
        words = [c for c in frames if getattr(c, "text", None)]
        self.assertLess(len(words) * 4, len(frames))
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, set(song.OWN_WORDS))

    def test_words_come_only_from_a_page_that_matches(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in song.LINES)
        self.assertEqual([c.commands for c in song.cues(noise)], [c.commands for c in self.plain])
        self.assertEqual([c.at for c in self.built], [c.at for c in self.plain])
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        rows, notes = song.slots("one line\nand another")
        self.assertTrue(notes)
        self.assertEqual(song.page_words(rows), {})

    def test_the_page_when_it_is_here(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        rows, notes = song.slots()
        self.assertEqual((len(rows), notes), (len(song.LINES), []))
        found = song.page_words(rows)
        self.assertEqual(set(found), set(song.PAGE_WORDS))
        for word in found.values():
            for c in self.built:
                if getattr(c, "text", None) == word:
                    self.assertNotIn(word, c.label.upper())

    def test_variety(self):
        looks = [str(getattr(c, "look", "")) for c in self.built]
        logos = [name for name in looks if name.startswith("logo:")]
        self.assertGreaterEqual(len(logos), 6)
        self.assertEqual(len(set(logos)), len(logos))
        self.assertGreaterEqual(len({name for name in looks if name.startswith(("beam:", "haze:", "geo:", "reel:"))}), 20)
        for (n, name), length in zip(song.BUILTINS.items(), (2, 2)):
            cue = next(c for c in self.built if getattr(c, "look", None) == name)
            self.assertAlmostEqual(cue.at, song.bar(n), places=3)
            self.assertGreaterEqual(self.built[self.built.index(cue) + 1].at - cue.at, length * song.BAR - 0.01)

    def test_haze_leads_nine_bars_and_the_drops_the_seed_picked(self):
        first, last = song.HAZE
        self.assertGreaterEqual(last - first, 8)
        for c in self.built:
            if song.bar(first, 0.5) < c.at < song.bar(last):
                self.assertTrue(str(c.look).startswith(("haze:", "beam:", "prog:")), c.label)
        self.assertEqual(song.HAZE_DROPS, (17, 81))
        for n in song.DROPS:
            until = {17: 33, 49: 65, 81: 89, 89: 97}[n]
            sweeps = [c for c in self.built if song.bar(n) <= c.at < song.bar(until) and str(getattr(c, "look", "")).startswith("haze:")]
            self.assertEqual(bool(sweeps), n in song.HAZE_DROPS, n)

    def test_the_score_begins_and_ends_the_same_then_dark(self):
        calls = [c for c in self.built if getattr(c, "text", None) == "LOVE ALL"]
        self.assertEqual(len(calls), 2)
        self.assertAlmostEqual(calls[1].at, song.bar(113), delta=0.01)
        for n, text in ((108, "NELLY FURTADO"), (110, "TIMBALAND"), (112, "PROMISCUOUS")):
            self.assertEqual(self.at(n).text, text)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 50)
                self.assertLessEqual(max(abs(v) for _, stroke in icon.draw(k) for p in stroke for v in p), 112, (name, k))

    def test_nothing_is_dropped_and_everything_fits_the_wire(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        for lyrics, cues in ((None, self.built), ("", self.plain), ("", public)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 200)
            for before, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, 0.0999, c.label)
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
                if c.at < song.bar(108):
                    self.assertLessEqual(c.at - before.at, 2.2 * song.BAR, c.label)


if __name__ == "__main__":
    unittest.main()
