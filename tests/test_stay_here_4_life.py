"""STAY HERE 4 LIFE: the three clocks, the blind and the clocks that grow, the drops, what may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import stay_here_4_life as song
from tests.test_list_opening import late_openings

AT = (9, .3)                                 # one of the places where a word from the page may be shown
PAGE = "\n".join(["Zkq - Stay Here 4 Life", *["zkq qxz vwq qzx"] * song.VOCALS[AT][0], *["[Any]", "qzx (vqx) zxq"] * 130])     # made up: nonsense
NONSENSE = ("zkq", "qxz", "qzx", "zxq", "vwq", "vqx")
NAMES = {"A$AP ROCKY", "BRENT FAIYAZ", "STAY HERE", "4 LIFE"}


class StayHere4Life(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "VOCALS", {AT: (song.VOCALS[AT][0], -1, hashlib.sha256(b"qzx").hexdigest()[:12])}):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def held(self, c):
        return self.plain[self.plain.index(c) + 1].at - c.at

    def in_rainbow(self, c):
        return song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001

    def test_song_and_its_three_clocks(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO),
                         ("STAY HERE 4 LIFE (feat. Brent Faiyaz)", "A$AP Rocky, Brent Faiyaz", "music/stay-here-4-life.mp3"))
        self.assertAlmostEqual(song.DURATION, 346.093, delta=1.5)
        for n, t in [(0, .036), (12, 38.436), (20, 64.036), (44, 140.836), (68, 217.636), (100, 237.345), (116, 270.655), (200, 301.4)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)
            self.assertAlmostEqual(song.bar_of(t), n, delta=.002)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (12, 20, 40, 44, 68, 100, 116))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)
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
        self.assertGreaterEqual(len(full), 6)

    def test_no_purple_or_green_before_the_prism(self):
        for c in self.bars(0, song.PEAK):
            if c.kind == show.FRAME:
                self.assertFalse({p[2] for p in c.points} & {art.COLORS["purple"], art.COLORS["green"]}, c.label)

    def test_more_light_through_the_blind_every_time(self):
        self.assertEqual([len(song.shafts(n)) for n in (1, 4, 12)], [2, 8, 24])
        counts = [len(c.points) // 2 for n, beat in ((15, 3.5), (39, 1.3), (69, 3.5), (120, 2.4)) for c in [self.at(n, beat)]]
        self.assertEqual(counts, [4, 8, 10, 12])
        opening = [self.at(n, beat).points for n, beat in ((2, .1), (2, 1.8), (3, .1), (3, 1.9), (4, .1), (4, 1.6))]
        self.assertEqual([p for p in opening], [song.blind(i) for i in range(1, 7)])

    def test_no_clock_twice(self):
        faces = [face for _, face, _, _ in song.CLOCKS]
        self.assertEqual(len(faces), len(set(faces)))
        for n, *_ in song.CLOCKS:
            self.assertGreaterEqual(len([c for c in self.bars(n, n + 2) if c.kind == show.FRAME]), 3)

    def test_eight_bars_of_light_and_no_picture(self):
        first, end = song.HAZE
        self.assertGreaterEqual(end - first, 8)
        looks = [getattr(c, "look", "") for c in self.bars(first, end) if c.kind != show.BLACKOUT]
        self.assertTrue(all(x.startswith(("haze:", "light:", "beam:", "hit")) for x in looks), looks)
        self.assertGreaterEqual(len(set(looks)), 16)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "light:"))}), 30)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for (n, beat), name in song.BUILTINS.items():
            c = self.at(n, beat)
            self.assertEqual(c.look, name)
            self.assertTrue(1.99 <= self.held(c) / 3.2 <= 4, c.label)

    def test_the_loud_bars_never_sit_still(self):
        for first, end in ((12, 20), (44, 52), (68, 72), (100, 114), (116, 122)):
            for n in range(first, end):
                self.assertGreaterEqual(len(self.bars(n, n + 1)), 2, n)
        for c in self.plain:
            if c.kind == show.FRAME:
                self.assertGreaterEqual(self.held(c), .5, f"{c.label}: gone before it is seen")

    def test_credits_long_enough_to_read_then_dark(self):
        shown = [c for c in self.plain if getattr(c, "text", None)]
        self.assertEqual({c.text for c in shown}, NAMES)
        self.assertEqual(set(song.OWN_WORDS), NAMES)
        for c in shown:
            self.assertGreaterEqual(self.held(c), 2.5, c.label)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertTrue(song.DURATION - 5 < self.plain[-1].at < song.DURATION)

    def test_words_never_turn_over(self):
        for c in [*self.plain, *self.paged, *song.cues()]:
            if getattr(c, "text", None):
                self.assertFalse(any(c.cnf[i] for i in (6, 7, 8)), c.label)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(*AT), 3), "qzx")])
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
        self.assertEqual(len(song.SUNG), 114)
        self.assertEqual(list(song.SUNG), sorted(song.SUNG))
        long = [(c.at, c.at + self.held(c)) for c in self.plain if getattr(c, "look", "").startswith(("prog:", "credit", "title"))]
        for i, (start, end) in enumerate(zip(song.SUNG, [*song.SUNG[1:], song.DURATION])):
            dark = any(song.bar(n) - song.BLACKOUT - .6 < start < song.bar(n) for n in song.DROPS)       # sung into the dark
            if dark or any(a - .5 <= start <= b for a, b in long) or 298 < start < 301:
                continue
            looks = [c for c in self.plain if c.kind != show.BLACKOUT and start - .6 <= c.at < max(end, start + 1.2)]
            self.assertTrue(looks, f"line {i + 1} from {song.where(start)}")

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "\n".join(["[Hook]\nzkq"] * 9), PAGE):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged, song.cues()):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1 - 1e-6, c.label)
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
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1 - 1e-6)


if __name__ == "__main__":
    unittest.main()
