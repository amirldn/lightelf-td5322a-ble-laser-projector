"""30 For 30: the grid, the count on the board, the drops, the words that may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import sza_30_for_30 as song
from tests.test_list_opening import late_openings

# A made-up page of the right length: nonsense, and a digest made up to match one place in it.
PAGE = "\n".join(["Zkq - 30 For 30", *["zkq qxz vwq qzx"] * 60, *["[Any]", "qzx (vqx) zxq"] * 45])
NONSENSE = ("zkq", "qxz", "qzx", "zxq", "vwq", "vqx")
WORD_AT = (38, .5)


class ThirtyForThirty(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "VOCALS", {WORD_AT: (song.VOCALS[WORD_AT][0], -1, hashlib.sha256(b"qzx").hexdigest()[:12])}):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("30 For 30 (with Kendrick Lamar)", "SZA, Kendrick Lamar", "music/sza-30-for-30.mp3"))
        self.assertAlmostEqual(song.DURATION, 278.277, delta=.1)
        self.assertEqual(song.BPM, 70)
        for n, t in [(0, 1.135), (16, 55.992), (25, 86.849), (36, 124.564), (45, 155.421), (49, 169.135), (60, 206.849), (76, 261.706), (80, 275.421)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (16, 25, 36, 45, 49, 60, 68, 76))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

    def test_the_count_climbs_to_thirty(self):
        shots = [c for c in self.plain if getattr(c, "made", None)]
        self.assertEqual([c.made for c in shots], [5, 10, 15, 20, 25, 27, 28, 29])
        self.assertTrue(all(c.look == "shot" for c in shots))
        titles = [c for c in self.plain if getattr(c, "look", "") == "title"]
        peak = [c for c in titles if song.bar(song.PEAK) <= c.at < song.bar(song.PEAK_END)]
        self.assertGreaterEqual(len(peak), 3)
        self.assertGreater(peak[0].at, shots[-1].at)
        for n in (19, 71):                                        # up on the board as it is sung
            self.assertEqual(self.at(n, .94).text, "30 FOR 30")

    def test_rainbow_only_at_the_peak(self):
        many = 0
        for c in self.plain:
            inside = song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001
            if c.kind == show.FRAME:
                colours = len({p[2] for p in c.points if p[2]})
                many += inside and colours >= 5
                self.assertTrue(inside or colours <= 3, c.label)
            elif show.is_program(c) and not inside:
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes}), 3, c.label)
        self.assertGreaterEqual(many, 6)

    def test_eight_bars_are_led_by_haze(self):
        looks = [getattr(c, "look", "") for c in self.bars(8, 16) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(looks), 14)
        self.assertTrue(all(x.startswith("haze:") or x == "riser" for x in looks), looks)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 5)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 16)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for n, name in song.BUILTINS.items():
            c = next(c for c in self.plain if abs(c.at - song.bar(n)) < .01)
            self.assertEqual(c.look, name)
            stays = self.plain[self.plain.index(c) + 1].at - c.at
            self.assertTrue(1.4 * song.BAR < stays <= 4 * song.BAR, name)

    def test_something_new_every_half_bar_in_the_drops(self):
        for first, end in ((16, 20), (25, 32), (36, 44), (45, 58), (60, 68), (68, 72), (76, 78)):
            counts = [len([c for c in self.bars(n, n + 1) if c.kind != show.BLACKOUT]) for n in range(first, end)]
            self.assertGreaterEqual(min(counts), 2, (first, counts))
            self.assertGreaterEqual(sum(counts), 2.7 * len(counts), (first, counts))

    def test_credits_then_dark(self):
        shown = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(shown, set(song.OWN_WORDS))
        self.assertTrue({"SZA", "KENDRICK LAMAR", "30 FOR 30"} <= {c.text for c in self.bars(76, 81) if getattr(c, "text", None)})
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertTrue(song.DURATION - 3 < self.plain[-1].at < song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        ours = set(song.OWN_WORDS)
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in ours]
        self.assertEqual(shown, [(round(song.bar(*WORD_AT), 3), "QZX")])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, ours)      # the real digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        self.assertEqual(song.slots()[1], [], "as many lines as are sung")
        shown = [c for c in song.cues() if getattr(c, "text", None) and c.text not in song.OWN_WORDS]
        self.assertIn(len(shown), (0, len(song.VOCALS)))
        for c in shown:
            self.assertTrue(c.look.startswith("icon:"), c.look)

    def test_every_sung_line_gets_its_picture(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 105)
        self.assertEqual(starts, sorted(starts))
        beach = next(n for n in song.BUILTINS if n > 8)
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.bar(80)])):
            if song.bar(8) <= start < song.bar(16) or song.bar(beach) - song.BEAT <= start < song.bar(34, 1):
                continue                                                   # beams alone; the projector's own drawing
            pictures = [c for c in self.plain if c.kind == show.FRAME and start - .6 * song.BEAT <= c.at < end + .3 * song.BEAT]
            self.assertTrue(pictures, f"line {i + 1} from {song.where(start)}")

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertTrue(song.cues(page))

    def test_limits(self):
        for cues in (self.plain, self.paged, song.cues()):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 2 * song.BAR + .01)

    def test_lists_open_on_time(self):
        for cues in (self.plain, self.paged):
            for label, late in late_openings(cues):
                self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)      # the shared kit's limit
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=310)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
