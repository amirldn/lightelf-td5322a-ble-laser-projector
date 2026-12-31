"""Checks on the drill figure, the tower, the five 1UPs, the colour plan, the safety limits and the command schedule."""
import asyncio
from pathlib import Path
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import settings
from shows.tracks import one_up as song


class OneUp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")
        for c in cls.built + cls.plain:                                            # a blackout has neither
            c.beat_at, c.scenes = getattr(c, "beat_at", c.at), getattr(c, "scenes", None)

    def at(self, n, beat=0.0):
        return next(c for c in self.built if abs(c.beat_at - song.bar(n, beat)) < .002)

    def during(self, a, b):
        return [c for c in self.built if song.bar(a) - .001 <= c.beat_at < song.bar(b) - .001]

    def test_the_measured_grid(self):
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (144, .004, 160.0))
        for n, t in ((16, 26.671), (40, 66.671), (72, 120.004), (82, 136.671)):
            self.assertAlmostEqual(song.bar(n), t, places=3)
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("One Up", "Central Cee", "music/one-up.mp3"))
        self.assertEqual(song.hits(17), (2, 3, 3.5))                               # drill: two kicks, and the clap on the and of 4
        self.assertEqual(song.hits(81), (0, 1, 2))

    def test_lists_cut_on_the_kicks_and_claps(self):
        locked = [c for c in self.built if getattr(c, "drums", None)]
        self.assertGreaterEqual(len(locked), 30)
        for c in locked:
            n, beat, beats = c.drums
            self.assertAlmostEqual(c.at, song.bar(n, beat), places=3)
            self.assertEqual(len(c.commands), 1, c.label)                          # no mode switch: the list starts as it lands
            cuts, t = [], 0.0
            for s in c.scenes[1:] + c.scenes[:1]:                                  # a list starts at its second scene
                cuts.append(t)
                t += s.seconds
            for k in range(n, n + 4):
                for h in song.hits(k):
                    after = 4 * (k - n) + h - beat
                    if 0 <= after < beats - .45:
                        self.assertLess(min(abs(x - after * song.BEAT) for x in cuts), .0501, f"{c.label}: bar {k} beat {h}")

    def test_the_title_lands_where_it_is_sung(self):
        ups = [c for c in self.built if getattr(c, "up", None) is not None]
        self.assertEqual([c.up for c in ups], [0, 1, 2, 3, 4])
        for c, n in zip(ups, song.UP):
            self.assertAlmostEqual(c.beat_at, song.bar(n, 2.93), places=3)
            self.assertAlmostEqual(c.beat_at - c.at, song.DRAWN_EARLY)
        self.assertEqual(len({str(c.points) for c in ups}), 5)                     # never the same way twice

    def test_the_tower_gains_a_block_a_level(self):
        towers = [c for c in self.built if getattr(c, "tower", None)]
        self.assertEqual([c.tower for c in towers], [1, 2, 3, 4, 5, 6, 6])
        tops = [max(p[1] for p in c.points) for c in towers]
        self.assertEqual(tops, sorted(tops))
        for c, n in zip(towers, song.LEVELS):
            self.assertLessEqual(song.bar(n) - .001, c.beat_at)
            self.assertLess(c.beat_at, song.bar(n, 2.1))
        self.assertGreaterEqual(towers[-1].at, song.bar(song.PEAK))

    def test_the_count_on_three_kicks(self):
        c = self.at(81)
        steps = c.scenes[1:] + c.scenes[:1]
        self.assertEqual([s.seconds for s in steps[:2]], [.4, .4])
        self.assertEqual(len({s.picture for s in steps}), 3)
        before = [x for x in self.built if x.kind == show.BLACKOUT and song.bar(80) < x.at < song.bar(81)]
        self.assertEqual(len(before), 1)

    def test_dark_before_every_drop(self):
        for n in song.DROPS:
            c = self.at(n)
            before = self.built[self.built.index(c) - 1]
            self.assertEqual(before.kind, show.BLACKOUT)
            self.assertAlmostEqual(c.at - before.at, song.DARK, places=3)
            self.assertTrue(show.is_program(c))

    def test_no_strobe(self):
        for c in self.built:
            for s in c.scenes or []:
                self.assertGreaterEqual(s.seconds, .2, c.label)
                self.assertNotEqual(s.group, "dots", c.label)

    def test_rainbow_only_at_the_peak(self):
        plan = {song.WHITE, song.GREEN, song.GOLD, song.BLUE, song.CYAN, song.RED}
        peak = {s.channels["color"] for c in self.during(song.PEAK, song.PEAK_END) for s in c.scenes or []}
        self.assertEqual(peak, set(song.HUES))
        for c in self.built:
            if song.bar(song.PEAK) - .001 <= c.beat_at < song.bar(song.PEAK_END) - .001:
                continue
            scenes, points = {s.channels.get("color") for s in c.scenes or []}, {p[2] for p in c.points or [] if p[2]}
            self.assertLessEqual(max(len(scenes), len(points)), 4 if getattr(c, "tower", None) else 3, c.label)
            self.assertLessEqual(scenes, plan, c.label)
            self.assertNotIn(art.COLORS["purple"], points, c.label)

    def test_variety(self):
        looks = [getattr(c, "look", None) or "" for c in self.built]
        for kind, least in (("logo:", 4), ("prog:", 2), ("haze:", 5)):
            self.assertGreaterEqual(len({x for x in looks if x.startswith(kind)}), least, kind)
        self.assertGreaterEqual(len({c.label for c in self.built if getattr(c, "drums", None)}), 20)
        for c in self.during(*song.HAZE_BARS):                                     # eight bars of beams, no pictures
            self.assertTrue(c.scenes or c.look.startswith("haze:"), c.label)
        self.assertEqual(song.HAZE_BARS, (0, 8))
        for a in (*range(16, 38), *range(40, 71), *range(72, 80), *range(82, 88)):
            self.assertTrue(self.during(a, a + 1), a)                              # something new in every bar of drums

    def test_every_line_has_a_picture(self):
        drawn = {c.row for c in self.built if getattr(c, "row", None)}
        titles = {1, 3, 17, 37, 45}                                                # these are the 1UPs
        bonus = {46, 47, 48, 49, 50}                                                   # the bonus stage plays over them
        self.assertEqual(set(song.ONSETS) - drawn - titles - bonus, set())
        for c in self.built:                                                       # and it comes while that line is sung
            row = getattr(c, "row", None)
            if row and row + 1 in song.ONSETS:
                (n, b), (n2, b2) = song.ONSETS[row], song.ONSETS[row + 1]
                self.assertGreater(c.beat_at, song.bar(n, b) - 1.6 * song.BEAT, c.label)
                self.assertLess(c.beat_at, song.bar(n2, b2) + 1.6 * song.BEAT, c.label)

    def test_credits_and_end(self):
        texts = [c.text for c in self.built if getattr(c, "text", None)]
        self.assertEqual(texts[-2:], [song.ARTIST.upper(), song.TITLE.upper()])
        for text in texts[-2:]:
            i = max(k for k, c in enumerate(self.built) if getattr(c, "text", None) == text)
            self.assertGreaterEqual(self.built[i + 1].send_start - self.built[i].at, 1.4, text)      # time to read it
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_the_page_never_supplies_unchecked_words(self):
        noise = "\n".join(["page"] + ["zkq zxq qxz qzx"] * (song.ROWS - 1))
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("private page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        self.assertTrue(all(slot.yours for slot in rows))
        for row in song.WORDS:
            word = song.token(rows, row)
            self.assertTrue(word)
            shown = [c for c in self.built if getattr(c, "row", None) == row and getattr(c, "text", None) == word]
            self.assertEqual(len(shown), 1, row)
            self.assertFalse(word in shown[0].label.upper().split(), row)          # assertFalse: a failure prints no word
        self.assertEqual([round(c.at, 3) for c in self.plain], [round(c.at, 3) for c in self.built])

    def test_public_artwork_fallback(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.built))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1 - 1e-6)

    def test_pacing_and_limits(self):
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 120)
            self.assertGreaterEqual(cues[0].at, 0)
            for c in cues[1:]:
                self.assertGreaterEqual(c.slack, .1 - 1e-6, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340)
                    self.assertEqual(c.cnf[5], 0, c.label)                         # no size pulse anywhere
                    self.assertTrue(any(c.cnf[6:]), c.label)

    def test_simulated_command_clock(self):
        class Simulation:
            t = -1
            last = -2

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
        self.assertAlmostEqual(clock.t, song.bar(song.END))


if __name__ == "__main__":
    unittest.main()
