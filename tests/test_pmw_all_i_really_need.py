"""PMW: the grid, the sign's life, the letters on their words, the drops, what may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import pmw_all_i_really_need as song
from tests.test_list_opening import late_openings

AT = (12, 1.8)                               # one of the places where a word from the page may be shown
PAGE = "\n".join(["Zkq - PMW", *["zkq qxz vwq qzx"] * song.VOCALS[AT][0], *["[Any]", "qzx (vqx) zxq"] * 110])      # made up: nonsense
NONSENSE = ("zkq", "qxz", "qzx", "zxq", "vwq", "vqx")
NAMES = {"PMW", "A$AP ROCKY", "SCHOOLBOY Q"}


class Pmw(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "VOCALS", {AT: (song.VOCALS[AT][0], -1, hashlib.sha256(b"qzx").hexdigest()[:12])}):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def signs(self, first, end):
        return [c for c in self.bars(first, end) if hasattr(c, "letters")]

    def in_rainbow(self, c):
        return song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO),
                         ("PMW (All I Really Need) (feat. ScHoolboy Q)", "A$AP Rocky, ScHoolboy Q", "music/pmw-all-i-really-need.mp3"))
        self.assertAlmostEqual(song.DURATION, 234.773, delta=1.5)
        self.assertEqual(song.BPM, 65)
        for n, t in [(0, .138), (4, 14.907), (24, 88.753), (32, 118.292), (48, 177.369), (52, 192.138), (60, 221.676)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (4, 24, 32, 48, 52, 60))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)
            if n != 24:                                                    # there the first letter is the hit: it is whole on its word
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")

    def test_rainbow_only_at_the_peak(self):
        for c in self.plain:
            if self.in_rainbow(c):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes}), 3, c.label)
        full = [c for c in self.plain if self.in_rainbow(c) and c.kind == show.FRAME and len({p[2] for p in c.points if p[2]}) >= 5]
        self.assertGreaterEqual(len(full), 5)

    def test_the_sign_is_wired_up_letter_by_letter_and_put_out_again(self):
        self.assertEqual([c.letters for c in self.signs(24, 26)], ["P", "PM", "PMW", "PMW"])
        self.assertEqual([c.letters for c in self.signs(28, 32)], list(song.BLINK))
        self.assertEqual([c.letters for c in self.signs(60, 63)], ["PMW", "PMW", "PM", "P", ""])
        steps = [c.step for c in self.bars(20, 24) if hasattr(c, "step")]
        self.assertEqual(steps, [0, 1, 2, 3, 4])                           # nearer every time
        self.assertEqual(sorted(m[0] for m in song.MILES), [m[0] for m in song.MILES])
        self.assertGreaterEqual(len([c for c in self.plain if getattr(c, "look", "") == "sign"]), 28)

    def test_letters_land_on_their_words(self):
        for half, (n, beat) in enumerate(((24, 0), (24, 2 + song.HOOK_WORDS[1]), (25, song.HOOK_WORDS[2]), (25, 2 + song.HOOK_WORDS[2]))):
            self.assertEqual(len(self.at(n, beat).letters), min(3, half + 1))

    def test_one_frame_is_wired_in_on_the_three_words(self):
        wired = [c for c in self.plain if getattr(c, "wiring", False)]
        self.assertEqual([round((c.at - song.bar(0)) / song.BAR, 3) for c in wired], [26.275, 54.275])
        for c in wired:
            points, ends = song.wired(("red",) * 3, "blue")
            self.assertEqual([p[:2] for p in c.points], [p[:2] for p in points], "not thinned: the order and count are the timing")
            sent = show.command_seconds(c.commands[-1])
            for end, word in zip(ends, song.HOOK_WORDS):
                done = c.at - sent * (1 - (13 + 5 * end) / (26 + 5 * len(points)))      # five bytes a point, and the header
                self.assertAlmostEqual(done, c.at - (song.HOOK_WORDS[2] - word) * song.BEAT, delta=.05)

    def test_the_power_goes_where_the_bass_does(self):
        for n, beat in song.CUTS:
            self.assertEqual(self.at(n, beat).kind, show.BLACKOUT)

    def test_eight_bars_led_by_haze(self):
        looks = [getattr(c, "look", "") for c in self.bars(*song.HAZE) if c.kind != show.BLACKOUT]
        haze = [x for x in looks if x.startswith("haze:")]
        self.assertGreaterEqual(len(haze), 14)
        self.assertGreater(len(haze), len(looks) / 2)
        self.assertEqual(len(haze), len(set(haze)), "never the same one twice")

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 5)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 20)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for n, (name, beat) in song.BUILTINS.items():
            c = self.at(n, beat)
            self.assertEqual(c.look, name)
            held = (self.plain[self.plain.index(c) + 1].at - c.at) / song.BAR
            self.assertTrue(2 <= held <= 4, held)

    def test_the_loud_bars_never_sit_still(self):
        for first in (24, 32, 52):
            counts = [len(self.bars(b, b + 1)) for b in range(first, first + 4)]
            self.assertGreaterEqual(min(counts), 2, counts)
            self.assertGreaterEqual(sum(counts), 12, counts)

    def test_credits_then_dark(self):
        shown = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(shown, NAMES)
        self.assertEqual(set(song.OWN_WORDS), NAMES | {"OPEN"})
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertTrue(song.DURATION - 5 < self.plain[-1].at < song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(*AT), 3), "QZX")])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)       # the real digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
        self.assertIn(len(shown), (0, len(song.VOCALS)))
        self.assertEqual(song.slots()[1], [])

    def test_every_sung_line_gets_a_look(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 94)
        self.assertEqual(starts, sorted(starts))
        built_in = [(self.at(n, beat).at, self.plain[self.plain.index(self.at(n, beat)) + 1].at) for n, (_, beat) in song.BUILTINS.items()]
        credits = (song.bar(56), song.bar(60))
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.bar(60)])):
            if any(a - song.BEAT <= start <= b for a, b in built_in) or credits[0] <= start < credits[1]:
                continue
            looks = [c for c in self.plain if c.kind != show.BLACKOUT and start - .6 * song.BEAT <= c.at < end - .1]
            self.assertTrue(looks, f"line {i + 1} from {song.where(start)}")

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "\n".join(["[Hook]\nzkq"] * 9), PAGE):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged, song.cues()):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), art.DRAW_POINT_BUDGET)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            for label, late in late_openings(cues):
                self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual([c.at for c in public], [c.at for c in self.plain])
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
