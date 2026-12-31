"""Checks on the five kicks, the dancer, the safety limits and the command schedule."""
import asyncio
from pathlib import Path
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import just_wanna_rock as song


class JustWannaRock(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")
        for c in cls.built + cls.plain:                                            # a blackout has neither
            c.beat_at, c.scenes = getattr(c, "beat_at", c.at), getattr(c, "scenes", None)

    def at(self, n, beat=0):
        return next(c for c in self.built if abs(c.beat_at - song.bar(n, beat)) < .002)

    def during(self, a, b):
        return [c for c in self.built if song.bar(a) - .001 <= c.beat_at < song.bar(b) - .001]

    def test_the_measured_grid(self):
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (150, .22, 123.925))
        for n, t in ((21, 33.82), (53, 85.02), (61, 97.82)):
            self.assertAlmostEqual(song.bar(n), t, places=3)
        self.assertAlmostEqual(song.slow(4), song.bar(5))          # four slow bars are five fast ones
        self.assertAlmostEqual(sum(song.GAPS), song.BAR)
        self.assertEqual([round(song.BEAT * k, 1) for k in song.KICKS], [round(sum(song.GAPS[:i]), 1) for i in range(5)])
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Just Wanna Rock", "Lil Uzi Vert", "music/just-wanna-rock.mp3"))

    def test_lists_cut_on_the_five_kicks(self):
        locked = [c for c in self.built if getattr(c, "locked", None) is not None]
        self.assertGreaterEqual(len(locked), 15)
        for c in locked:
            self.assertAlmostEqual(c.at, song.bar(int((c.at - song.BAR0) / song.BAR + 1e-6), song.KICKS[c.locked]), places=3)
            self.assertEqual(len(c.commands), 1, c.label)                          # no mode switch: the list starts as it lands
            steps = c.scenes[1:] + c.scenes[:1]                                    # a list starts at its second scene
            self.assertEqual([s.seconds for s in steps], [song.GAPS[(c.locked + i) % 5] for i in range(5)], c.label)

    def test_the_pickup_becomes_the_peak_on_the_downbeat(self):
        c = self.at(60, 3)
        steps = c.scenes[1:] + c.scenes[:1]
        self.assertEqual(steps[0].seconds, .4)
        self.assertAlmostEqual(c.at + steps[0].seconds, song.bar(61))
        self.assertEqual([s.seconds for s in steps[1:]], list(song.GAPS))
        self.assertEqual(len({s.channels["color"] for s in steps[1:]}), 5)

    def test_the_dancer_lands_on_the_kicks(self):
        danced = [c for c in self.built if getattr(c, "dance", None) is not None]
        self.assertGreaterEqual(len(danced), 12)
        for c in danced:
            beat = ((c.beat_at - song.BAR0) / song.BEAT) % 4
            self.assertAlmostEqual(beat, song.KICKS[c.dance], places=3, msg=c.label)
            self.assertAlmostEqual(c.beat_at - c.at, song.DRAWN_EARLY)

    def test_no_strobe(self):
        for c in self.built:
            for s in c.scenes or []:
                self.assertGreaterEqual(s.seconds, .2, c.label)
                self.assertNotEqual(s.group, "dots", c.label)
            if c.scenes and not song.bar(60) < c.at < song.bar(69):
                colors = [s.channels.get("color") for s in c.scenes]
                self.assertLessEqual(sum(a != b for a, b in zip(colors, colors[1:] + colors[:1])), 4 if len(colors) > 5 else 2, c.label)
        darks = [c.at for c in self.built if c.kind == show.BLACKOUT]
        self.assertTrue(all(b - a > 3 for a, b in zip(darks, darks[1:])))

    def test_dark_before_every_drop(self):
        for c in (self.at(21), self.at(53), self.at(60, 3)):
            before = self.built[self.built.index(c) - 1]
            self.assertEqual(before.kind, show.BLACKOUT)
            self.assertAlmostEqual(c.at - before.at, song.DARK, places=3)
            self.assertTrue(show.is_program(c))

    def test_rainbow_only_at_the_peak(self):
        for c in self.built:
            colors = {p[2] for p in c.points or [] if p[2]} | {s.channels.get("color") for s in c.scenes or []}
            if song.bar(60, 2.9) <= c.at < song.bar(song.PEAK_END):
                continue
            self.assertLessEqual(len(colors), 3, c.label)
            if c.scenes:
                self.assertLessEqual(colors, {song.WHITE, song.RED, song.GREEN}, c.label)
            if c.points:
                self.assertLessEqual(colors, {art.COLORS[k] for k in ("white", "red", "green")}, c.label)
        self.assertEqual(len({p[2] for p in self.at(62).points if p[2]}), 5)

    def test_variety(self):
        looks = [getattr(c, "look", None) or "" for c in self.built]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith("prog:")}), 2)
        self.assertGreaterEqual(len({x for x in looks if x.startswith("haze:")}), 5)
        self.assertGreaterEqual(len({c.label for c in self.built if getattr(c, "locked", None) is not None}), 8)
        a, b = song.HAZE_BARS
        for c in self.during(a, b):                                                # eleven bars of beams, no pictures
            self.assertTrue(c.scenes or c.look.startswith("haze:"), c.label)
        for a in range(21, 37):                                                    # something new in every bar of the drops
            self.assertTrue(self.during(a, a + 1), a)
        for a in (*range(53, 60), *range(61, 69)):
            self.assertTrue(self.during(a, a + 1) or a == 61, a)

    def test_credits_and_end(self):
        texts = [c.text for c in self.built if getattr(c, "text", None)]
        self.assertEqual(texts[-2:], [song.ARTIST.upper(), song.TITLE.upper()])
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_the_page_never_supplies_unchecked_words(self):
        noise = "\n".join(["page"] + ["zkq zxq qxz qzx"] * song.ROWS)
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual([(c.at, c.label) for c in self.plain], [(c.at, c.label) for c in self.built])

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("private page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        self.assertTrue(all(slot.yours for slot in rows))
        for row in song.WORDS:
            word = song.token(rows, row)
            self.assertTrue(word)
            cue = next(c for c in self.built if getattr(c, "row", None) == row and getattr(c, "text", None))
            self.assertTrue(cue.text == word)
            self.assertNotIn(word, cue.label.upper().split())

    def test_public_artwork_fallback(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.built))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)

    def test_pacing_and_limits(self):
        for name in ("kick_dancer",):
            self.assertLessEqual(max(art.frame_bounds(icons.icon(name, k, size=330)) for k in range(len(song.STEPS))), 340)
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 90)
            self.assertGreaterEqual(cues[0].send_start, 0)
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
        self.assertAlmostEqual(clock.t, song.bar(song.END))


if __name__ == "__main__":
    unittest.main()
