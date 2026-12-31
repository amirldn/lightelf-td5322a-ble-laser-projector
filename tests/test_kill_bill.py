"""Checks on Kill Bill: the grid, the blade on every return, the cut, the calm bars, the peak and the command schedule."""
import asyncio
import unittest

from lightelf import art, show
from shows import icons
from shows.tracks import kill_bill as song


def colours(cue) -> set:
    """The colours a cue puts on the wall."""
    if cue.kind == show.FRAME:
        return {p[2] for p in cue.points if p[2]}
    return {s.channels.get("color") for s in cue.scenes or () if s.channels.get("dimmer", 255)}


class KillBill(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.built = song.cues()
        cls.plain_score = song.score("")
        cls.plain = song.cues("")

    def at(self, n, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n)) < 0.001)

    def between(self, a, b, cues=None):
        return [c for c in cues or self.built if song.bar(a) - 0.001 <= c.at < song.bar(b) - 0.001]

    def test_the_song_and_its_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Kill Bill (feat. Doja Cat)", "SZA, Doja Cat"))
        self.assertEqual(song.AUDIO, "music/kill-bill.mp3")
        self.assertAlmostEqual(song.DURATION, 175.837, places=3)
        for n, t in ((4, 11.140), (8, 21.927), (12, 32.710), (20, 54.286), (28, 75.841), (40, 108.202), (48, 129.774), (56, 151.347), (62, 167.528)):
            self.assertAlmostEqual(song.bar(n), t, delta=0.03)      # the measured low-band attacks

    def test_every_return_is_the_blade_out_of_the_dark(self):
        self.assertEqual(song.DROPS, {4: 1, 20: 2, 40: 3, 48: 4, 56: 1})
        for cues in (self.built, self.plain):
            for n, count in song.DROPS.items():
                cue = self.at(n, cues)
                before = cues[cues.index(cue) - 1]
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertGreaterEqual(cue.send_start - before.at, 0.65)
                self.assertEqual(len(cue.points), 2 * count)         # so small that it is whole on the beat
                self.assertGreaterEqual(cue.slack, 0.1)

    def test_the_cut(self):
        whole = art.to_points([[[-100, -100], [100, -100], [100, 100], [-100, 100], [-100, -100]]], 7, steps=2)
        for angle in (0, 24, 62, 90, 118, 152):
            u = song.math.radians(angle)
            side = [p[1] * song.math.cos(u) - p[0] * song.math.sin(u) for p in song.halves(whole, angle, 80, 50)]
            self.assertTrue(all(abs(s) >= 39 for s in side), angle)  # nothing is left in the gap
            self.assertTrue(min(side) < 0 < max(side), angle)
        for s in (self.score, self.plain_score):
            cut = [c for c in s.cues if getattr(c, "cut", False)]
            self.assertGreaterEqual(len(cut), 25)
            for c in cut:                                            # props only: never a person
                self.assertFalse(any(w in c.label for w in ("figure", "face", "profile", "eye", "hand,")), c.label)
            for a in (20, 40, 56):                                   # every phrase of every hook is cut
                self.assertGreaterEqual(sum(song.bar(a) <= c.at < song.bar(a + 7) for c in cut), 5, a)

    def test_the_keepsakes_are_never_the_same(self):
        for cues in (self.score.cues, self.plain_score.cues):
            seen = [getattr(c, "keepsake", None) for c in cues if getattr(c, "keepsake", None)]
            self.assertEqual(seen[::2], list(song.KEEPSAKES))
            self.assertEqual(seen[1::2], list(song.KEEPSAKES))

    def test_one_rainbow(self):
        for score in (self.score, self.plain_score):
            for c in score.cues:
                if c.kind == show.BLACKOUT:
                    continue
                if song.bar(song.PEAK) - 0.001 <= c.at < song.bar(song.PEAK_END) - 0.001:
                    continue
                self.assertLessEqual(len(colours(c)), song.MOST_COLORS, c.label)
                if show.is_program(c):
                    self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
        self.assertGreaterEqual(len(colours(self.at(48 + 1.05 / 4))), 6)

    def test_the_haze_bars(self):
        a, b = song.HAZE
        self.assertEqual(b - a, 8)
        led = [c for c in self.between(a, b) if c.kind != show.BLACKOUT and not getattr(c, "names", None) and not getattr(c, "text", None)]
        self.assertGreaterEqual(len(led), 9)
        self.assertGreaterEqual(sum(show.is_program(c) for c in led), 6)

    def test_looks(self):
        looks = [c.look for c in self.score.cues if getattr(c, "look", None)]
        self.assertGreaterEqual(len({n for n in looks if n.startswith(("mark:", "logo:"))}), 5)
        progs = [c for c in self.score.cues if getattr(c, "look", "").startswith("prog:")]
        self.assertGreaterEqual(len({c.look for c in progs}), 2)
        self.assertTrue(all(not c.scenes[0].channels.get("size") for c in progs))      # full size
        lotus = next(c for c in progs if "animation" in c.look)                        # alone for two bars
        self.assertGreaterEqual(min(c.at for c in self.score.cues if c.at > lotus.at) - lotus.at, 2 * song.BAR - 0.001)
        lines = {c.label for c in self.built if show.is_program(c) and "prog:" not in c.label} | {n for n in looks if n.startswith(("haze:", "beam:", "reel:"))}
        self.assertGreaterEqual(len(lines), 8)

    def test_words(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(len(song.ONSETS)))
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        ours = {*song.CREDITS, " ".join(song.NAME), " ".join((*song.CREDITS, *song.NAME))}
        self.assertEqual({c.text for c in self.plain_score.cues if getattr(c, "text", None)}, ours)
        self.assertEqual([c.at for c in self.plain], [c.at for c in self.built])
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the private page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        self.assertTrue(all(slot.yours for slot in rows))
        said = {self.score.word(name) for name in song.WORDS}
        self.assertNotIn(None, said)
        self.assertEqual({c.text for c in self.score.cues if getattr(c, "text", None)}, ours | said)
        for c in self.built:                                         # and no label gives one away
            self.assertFalse(said & {w.upper() for w in song.tokens(c.label)}, "a label holds a sung word")

    def test_credits_then_dark(self):
        first = [c.text for c in self.score.cues if getattr(c, "text", None)][:3]
        self.assertEqual(first, [*song.CREDITS, " ".join(song.NAME)])
        self.assertIn("End card", self.built[-2].label)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(len(icons.icon(name, k, song.SUN, 300)), 60, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, song.SUN, 300)), 375, name)

    def test_pacing_and_limits(self):
        for score, cues in ((self.score, self.built), (self.plain_score, self.plain)):
            self.assertEqual(score.missed, [])
            self.assertGreaterEqual(len(cues), 155)
            self.assertGreaterEqual(cues[0].send_start, -1.1)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, 0.1, c.label)
                self.assertGreaterEqual(c.at - prev.at, 0.43, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20, c.label)

    def test_simulated_command_clock(self):
        class Simulation:
            t = -2.0
            last = -3.0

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
