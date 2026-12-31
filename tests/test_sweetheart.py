"""Sweetheart: the grid, the drops, her pictures on their lines, the private words, and what the projector can take."""
import asyncio
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import sweetheart as song


class Sweetheart(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built = song.cues()
        cls.plain = song.cues("")

    def at(self, n, beat=0, cues=None):
        found = [c for c in (cues or self.built) if abs(c.at - song.bar(n, beat)) < .001]
        self.assertTrue(found, f"no cue at bar {n}:{beat}")
        return found[0]

    def inside(self, first, last):
        return [c for c in self.built if song.bar(first) - .001 <= c.at < song.bar(last) - .001]

    def test_recording_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Sweetheart (feat. Fivio Foreign)", "Pop Smoke, Fivio Foreign"))
        self.assertEqual((song.BPM, song.BAR0, song.DURATION, song.AUDIO), (141.0, -0.020, 156.376, "music/sweetheart.mp3"))
        for n, seconds in ((8, 13.597), (28, 47.640), (48, 81.682), (72, 122.533)):
            self.assertAlmostEqual(song.bar(n), seconds, delta=.002)

    def test_drops_open_from_the_dark(self):
        for n in song.DROPS:
            strike = self.at(n)
            dark = self.built[self.built.index(strike) - 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(strike.at - dark.at, 1)
            self.assertTrue(show.is_program(strike))        # its first light is on the beat, nothing traces in early

    def test_no_bar_of_a_hook_repeats_the_one_before(self):
        for first in (8, 48, 72):
            labels = [c.label for c in self.inside(first, first + 7.5)]
            self.assertGreaterEqual(len(labels), 9)
            self.assertEqual(len(labels), len(set(labels)))

    def test_every_picture_is_on_its_line(self):
        for cues in (self.built, self.plain):
            for role, (n, beat) in song.ONSETS.items():
                cue = self.at(n, beat, cues)
                self.assertEqual(cue.kind, show.FRAME, role)
                self.assertEqual(cue.role, role)

    def test_cards_multiply(self):
        self.assertIn("two of her cards", self.at(14, 2).label)
        self.assertIn("five of her cards", self.at(*song.ONSETS["hook 2 wakes"]).label)
        self.assertIn("nine of her cards", self.at(*song.ONSETS["hook 3 wakes"]).label)
        self.assertEqual(len({p[2] for p in self.at(73, 1).points if p[2]}), 6)
        self.assertIn("eyes shut", self.at(5, 1).label)
        self.assertEqual(self.at(5, 1).points, self.at(89, 0).points)      # she ends as she began

    def test_the_only_rainbow_is_the_peak(self):
        for c in self.built:
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001 or getattr(c, "look", "").startswith("prog:"):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual({p[2] for p in c.points if p[2]}, {1, 6, 7}, c.label)      # red, pink, white
            elif show.is_program(c):
                lit = {s.channels.get("color") for s in c.scenes if s.channels.get("on", 1)} - {None}
                self.assertLessEqual(lit, {song.m.WHITE, song.m.RED, song.m.VIOLET}, c.label)

    def test_haze_section_logos_and_builtins(self):
        haze = [c for c in self.inside(*song.HAZE_BARS) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(haze), 12)
        looks = [c.look for c in haze if getattr(c, "look", None)]
        self.assertTrue(all(name.startswith("haze:") for name in looks))
        self.assertGreaterEqual(len(set(looks)), 12)
        for n in song.DROPS:
            found = any((getattr(c, "look", None) or "").startswith("haze:") for c in self.inside(n, n + 8))
            self.assertEqual(found, n in song.HAZE_DROPS, n)
        logos = [c.look for c in self.built if (getattr(c, "look", None) or "").startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(logos), len(set(logos)))
        builtins = [c.look for c in self.built if (getattr(c, "look", None) or "").startswith("prog:")]
        self.assertEqual(builtins, list(song.BUILTINS.values()))

    def test_credits_title_then_dark(self):
        texts = [c.text for c in self.plain if getattr(c, "text", None)]
        self.assertEqual(texts, [song.WORD, *song.CREDITS, song.WORD])
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    def test_words_stay_private(self):
        self.assertEqual(song.selected(""), {})
        self.assertEqual(song.selected("\n".join("zkq zxq qxz qzx" for _ in range(80))), {})      # not the page: nothing from it
        chosen = song.selected()
        if not chosen:
            self.skipTest("the lyrics page is optional")
        self.assertEqual(set(chosen), set(song.WORDS))
        for role, word in chosen.items():
            self.assertTrue(self.at(*song.ONSETS[role]).text == word, role)
        self.assertEqual([(c.at, c.label) for c in self.built], [(c.at, c.label) for c in self.plain])

    def test_her_drawings(self):
        for name, icon in song.MINE.items():
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 80, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 375, name)

    def test_what_the_projector_can_take(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        for lyrics, cues in ((None, self.built), ("", self.plain), ("", public)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertEqual(len(cues), len(self.built))
            self.assertGreaterEqual(cues[0].send_start, 0)
            for previous, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertGreaterEqual(c.at - previous.at, .48, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)
                    self.assertTrue(any(c.cnf[6:]), c.label)
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20, c.label)

    def test_every_cue_lands_on_a_simulated_clock(self):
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
