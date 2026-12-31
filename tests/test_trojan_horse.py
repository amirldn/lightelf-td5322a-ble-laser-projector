"""Checks on Trojan Horse: two tempos, drops, the knight's story, the page's words and the command schedule."""
import asyncio
import re
from pathlib import Path
import unittest

from lightelf import art, show
from shows import icons
from shows.tracks import trojan_horse as song


def looks(cues, *starts):
    return [c.look for c in cues if getattr(c, "look", "").startswith(starts)]


class TrojanHorse(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        return next(c for c in cues or self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def before(self, cue):
        return self.plain[self.plain.index(cue) - 1]

    def test_single_and_both_tempos(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Trojan Horse", "Dave, Central Cee"))
        self.assertEqual((song.AUDIO, song.DURATION), ("music/trojan-horse.mp3", 248.867))
        for n, t in [(0, .097), (16, 27.923), (56, 97.488), (79, 137.488), (106, 184.445), (116, 201.742), (136, 236.028)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertLess(abs(song.bar(song.JOIN) - (song.BAR0 + song.JOIN * song.BAR)), .03)        # the grids meet
        for n in range(0, 143):
            self.assertAlmostEqual(song.bars(song.bar(n, 1.5)), n + .375, places=6)

    def test_drops_come_out_of_the_dark_on_the_kick_with_the_star_on_the_snare(self):
        points = []
        for n, snare in [(16, 2), (56, 2), (79, 3), (106, 2), (116, 2)]:
            self.assertIn(n, song.DROPS)
            strike = self.at(n)
            self.assertTrue(show.is_program(strike))
            self.assertEqual(self.before(strike).kind, show.BLACKOUT)
            self.assertGreaterEqual(strike.at - self.before(strike).at, 1.0)
            star = self.at(n, snare)
            self.assertTrue(star.star)
            points.append(star.points)
        self.assertEqual(len(set(map(str, points))), 5)
        self.assertLess(len(points[0]), len(points[1]))
        self.assertFalse(any(p[2] == 1 for p in points[0] + points[1]))                                # red comes later
        self.assertTrue(any(p[2] == 1 for p in points[2]))
        self.assertFalse([c for c in self.plain if song.bar(78) < c.at < song.bar(79)])               # a bar of nothing

    def test_the_knight_gets_in_and_the_king_falls_on_the_last_hit(self):
        self.assertEqual(self.at(88, 1.63).text, "TROJAN")
        self.assertEqual(self.at(89, 1.8).text, "HORSE")
        self.assertEqual(self.at(89, 3.8).icon, "chess_inside")
        self.assertEqual((self.at(136).icon, self.at(136).text), ("chess_king", "MATE"))
        self.assertAlmostEqual(self.at(136).at, 236.03, delta=.01)
        self.assertEqual(self.at(139).text, "DAVE CENTRAL CEE")
        self.assertEqual(self.at(141).text, "TROJAN HORSE")
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_spectrum_only_at_the_switch(self):
        lo, hi = song.bar(song.PEAK), song.bar(song.PEAK_END)
        for c in self.built:
            if lo <= c.at < hi or getattr(c, "look", "").startswith("prog:"):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(sc.channels.get("flow", 0) >= 128 for sc in c.scenes), c.label)
                self.assertLessEqual(len({sc.channels["color"] for sc in c.scenes if "color" in sc.channels}), 3, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(116, 2).points if p[2]}), 6)

    def test_variety(self):
        logos = looks(self.plain, "logo:")
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(set(logos)), len(logos))
        self.assertGreaterEqual(len(set(looks(self.plain, "geo:", "haze:", "reel:", "beam:"))), 20)
        self.assertEqual(len(set(looks(self.plain, "prog:"))), 2)
        self.assertGreaterEqual(len(looks(self.plain, "beam:")), 30)
        intro = [c for c in self.plain if song.bar(0) <= c.at < song.bar(8)]
        self.assertFalse([c for c in intro if getattr(c, "icon", None) or getattr(c, "text", None)])
        self.assertEqual(len(looks(intro, "haze:")), 8)
        self.assertLessEqual(max(c.at - p.at for p, c in zip(self.plain, self.plain[1:]) if song.bar(16) < p.at < song.bar(135)
                                 and p.kind != show.BLACKOUT and not getattr(p, "look", "").startswith("prog:")), 2.4)

    def test_beams_are_cut_on_the_drums(self):
        for n, beat, k in ((40, 0, 0), (41, 0, 1)):
            scenes = song.drummed(n, beat, 4, song.motion.sweep(3, 7, k), song.WHITE, song.RED, song.BLUE)
            order, t, lit = scenes[1:] + scenes[:1], 0, {}                    # a list starts at its second scene
            for sc in order:
                lit[round(t, 1)] = sc.channels.get("color")
                t += sc.seconds
            self.assertAlmostEqual(t, song.BAR, delta=.06)
            for hit, what in song.HITS[n % 2]:
                if what in ("kick", "snare"):
                    want = song.WHITE if what == "kick" else song.RED
                    self.assertIn(want, [c for at, c in lit.items() if abs(at - hit * song.G.beat) <= .06], (n, hit, what))

    def test_own_drawings(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 50)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=318)), 340)

    def test_a_page_never_supplies_unchecked_words(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(len(song.LINE_STARTS)))
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        allowed = {w for text in song.OWN_WORDS for w in text.split()}
        self.assertEqual({w for c in self.plain for w in (getattr(c, "text", None) or "").split()}, allowed)

    def test_the_real_page(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the private page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        source = Path(song.__file__).read_text().upper()
        for key in song.VOCALS:
            word = song.token(rows, key)
            self.assertTrue(word, key)
            cue = self.at(*key, cues=self.built)
            self.assertTrue(cue.text == word, key)
            self.assertFalse(any(word in c.label.upper() for c in self.built), key)
            self.assertIsNone(re.search(rf"\b{word}\b", source), key)

    def test_pacing_and_limits(self):
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 200)
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertGreaterEqual(c.at - prev.at, .48, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertEqual(c.cnf[5], 0, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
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


if __name__ == "__main__":
    unittest.main()
