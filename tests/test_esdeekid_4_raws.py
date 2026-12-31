"""Checks on the grid, the light tubes, the flicker limit, the pictures and the command schedule of 4 Raws."""
import asyncio
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import esdeekid_4_raws as song

LINES = 63


class FourRaws(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        return next(c for c in cues or self.built if abs(c.at - song.bar(n, beat)) < .001)

    def test_single_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("4 Raws", "EsDeeKid", "music/esdeekid-4-raws.mp3"))
        self.assertEqual((song.BPM, song.BAR0, song.DURATION), (144.0, .007, 146.667))
        self.assertAlmostEqual(song.bar(88), song.DURATION, delta=.01)      # the file is 88 whole bars
        for n, t in [(8, 13.340), (58, 96.674), (80, 133.340)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_unknown_pages_put_nothing_on_the_wall(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(LINES))
        self.assertNotIn("zkq", song.slot_report(noise, words=True))
        self.assertEqual([c.commands for c in self.plain], [c.commands for c in song.cues(noise)])
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, {song.ARTIST.upper(), song.TITLE.upper()})
        self.assertEqual([c.at for c in self.plain], [c.at for c in self.built])
        self.assertEqual([c.label.split(" over ")[0] for c in self.plain], [c.label.split(" over ")[0] for c in self.built])

    def test_page_when_available(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("private page is optional")
        rows, notes = song.slots()
        self.assertEqual((notes, len(rows)), ([], LINES))
        shown = {c.text for c in self.built if getattr(c, "text", None)}
        source = Path(song.__file__).read_text().upper()
        for line in song.VOCAL:
            word = song.token(rows, line)
            self.assertTrue(word, line)
            self.assertIn(word, shown)
            self.assertFalse(any(word in c.label.upper() for c in self.built), line)
            self.assertFalse(word in source, line)        # nor beside its own digest

    def test_every_line_has_something_to_look_at(self):
        for cues in (self.built, self.plain):
            self.assertEqual({n for c in cues for n in getattr(c, "lines", ())}, set(range(LINES)))

    def test_hook_rhymes_land_on_the_downbeat(self):
        for g, start in enumerate(song.HOOKS):
            for i, passes in enumerate(song.HOOK):
                if passes[g]:
                    self.assertTrue(self.at(start + i + 1).label.startswith(f"{passes[g][1][0]} / "))
        for i in range(len(song.HOOK)):       # the same line never gets the same pair of pictures twice
            told = [p for p in song.HOOK[i] if p]
            self.assertEqual(len(set(told)), len(told))

    def test_drops_come_out_of_the_dark(self):
        for n in song.DROPS:
            cue = self.at(n)
            self.assertTrue(show.is_program(cue))       # first light is on the beat; a frame would trace in early
            dark = self.built[self.built.index(cue) - 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(cue.at - dark.at, song.BLACKOUT, places=3)

    def test_the_tubes_never_strobe(self):
        """docs/show-craft.md, principle 16: no cut faster than 0.2 s and never full-frame on and off."""
        for c in self.built:
            if not show.is_program(c):
                continue
            steps = []
            for sc in c.scenes:         # show.build may split the opening look in two; the wall sees one
                look = (sc.group, sc.picture, tuple(sorted(sc.channels.items())))
                if steps and steps[-1][0] == look:
                    steps[-1][1] += sc.seconds
                else:
                    steps.append([look, sc.seconds])
            if len(steps) > 1 and steps[0][0] == steps[-1][0]:      # the list loops
                steps[0][1] += steps.pop()[1]
            for look, seconds in steps:
                if len(steps) > 1:
                    self.assertGreaterEqual(round(seconds, 3), song.FASTEST, c.label)
                self.assertNotEqual(look[0], "dots", c.label)       # motion.OFF, the dark half of a strobe
            hues = [dict(look[2]).get("color") for look, _ in steps]
            swaps = sum(a != b for a, b in zip(hues, hues[1:] + hues[:1]))
            self.assertLessEqual(swaps / sum(seconds for _, seconds in steps), 2.5, c.label)
        darks = [c.at for c in self.built if c.kind == show.BLACKOUT]
        self.assertEqual(len(darks), len(song.DROPS) + 1)

    def test_white_and_red_until_the_overload(self):
        for c in self.built:
            peak = song.bar(song.PEAK) <= c.at < song.bar(song.PEAK_END)
            if c.kind == show.FRAME:
                hues = {p[2] for p in c.points if p[2]}
                self.assertTrue(peak or hues <= {song.motion.C["white"], song.motion.C["red"]}, c.label)
            elif show.is_program(c) and not peak:
                self.assertLessEqual({sc.channels.get("color") for sc in c.scenes}, {song.WHITE, song.RED}, c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(58, 2.8).points if p[2]}), 6)

    def test_the_tubes_wear_out(self):
        self.assertEqual(song.wear(8), 0)
        self.assertEqual(song.wear(72), 1)
        self.assertEqual(len(song.tube(-318, "white", 0)), 2)
        self.assertEqual(len(song.tube(-318, "white", 1)), 5)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.built]
        logos = [name for name in looks if name.startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(set(logos)), len(logos))
        self.assertGreaterEqual(len({name for name in looks if name.startswith(("haze:", "beam:"))}), 16)
        for n in song.BUILTINS:
            c = self.at(n)
            self.assertTrue(c.look.startswith("prog:"))
            self.assertAlmostEqual(self.built[self.built.index(c) + 1].at - c.at, 2 * song.BAR, delta=.5 * song.BAR)
        intro = [c for c in self.built if c.at < song.bar(6, 2)]
        self.assertGreaterEqual(sum(c.look.startswith("haze:") for c in intro), 9)
        self.assertEqual(song.HAZE_DROPS, (58,))
        self.assertTrue(self.at(59, 1.4).look.startswith("haze:"))

    def test_own_pictures(self):
        for name in song.MINE:
            for k in range(4):
                points = song.P(name, k, size=250)
                self.assertLessEqual(len(points), 50, name)
                self.assertLessEqual(art.frame_bounds(points), 340, name)

    def test_credits_then_dark(self):
        self.assertEqual(self.at(81).text, song.TITLE.upper())
        self.assertEqual(self.at(84).text, song.ARTIST.upper())
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_public_artwork_fallback(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.built))

    def test_pacing_and_limits(self):
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(len(cues), 135)
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(round(c.slack, 3), .1, c.label)
                self.assertGreaterEqual(c.at - prev.at, .48, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)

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
