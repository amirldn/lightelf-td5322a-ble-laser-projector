"""Super Rich Kids: the grid, the glasses, the piano, the searchlights, the drops, the words that may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import super_rich_kids as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"Zkq - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.SUNG)])
NONSENSE = ("zkq", "qxz", "vwq", "qzx")
MADE_UP = {at: (line, -1, hashlib.sha256(b"qzx").hexdigest()[:12]) for at, (line, _, _) in song.VOCALS.items()}
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class SuperRichKids(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain}
        with patch.object(song, "VOCALS", MADE_UP):
            cls.shows["made-up page"] = song.cues(PAGE)
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def looks(self, prefix, first=0, end=77):
        return [c for c in self.bars(first, end) if getattr(c, "look", "").startswith(prefix)]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Super Rich Kids", "Frank Ocean, Earl Sweatshirt", "music/super-rich-kids.mp3"))
        self.assertAlmostEqual(song.DURATION, 304.760, delta=.05)
        self.assertEqual(song.BPM, 60.5)
        for n, t in [(1, 4.123), (2, 8.090), (22, 87.429), (46, 182.636), (62, 246.107), (74, 293.710)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_rooms_open_with_a_list_out_of_the_dark_on_the_bar_line(self):
        self.assertTrue(set(song.DROPS) <= set(song.DARKS))
        for every in self.shows.values():
            for n in song.DARKS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

    def test_the_glasses_add_up_and_are_taken_away(self):
        towers = self.looks("tower")
        self.assertEqual([c.stage for c in towers], ["one glass", "three glasses", "six, poured", "ten, poured", "ten, running over", "six, empty", "three, empty", "the last glass"])
        self.assertTrue(song.bar(song.PEAK) < towers[4].at < song.bar(song.PEAK_END))
        self.assertEqual(self.bars(74, 75)[0], towers[-1])
        for stage in song.STAGES:
            points = icons.render(song.champagne_tower(stage), ("white", "yellow"), 318)
            self.assertLessEqual(len(points), 125, stage)
            self.assertLessEqual(art.frame_bounds(points), 340, stage)

    def test_the_piano_is_stamped_on_the_beat(self):
        first = self.at(1)
        self.assertTrue(show.is_program(first))
        white = [i for i, s in enumerate(first.scenes) if s.channels.get("color") == song.m.WHITE and s.channels.get("zoom") == 0]
        self.assertGreaterEqual(len(white), 4)
        self.assertAlmostEqual(sum(s.seconds for s in first.scenes), 4 * song.BEAT, delta=.15)
        self.assertGreaterEqual(len(self.looks("keys")), 6)

    def test_the_bridge_is_eight_bars_of_beams(self):
        first, end = song.SEARCH
        self.assertEqual(end - first, 8)
        cues = [c for c in self.bars(first, end) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(cues), 18)
        self.assertTrue(all(c.look.startswith(("haze:", "reel:")) for c in cues), [c.look for c in cues])
        red = [c for c in cues if COLOURS(c) == {art.COLORS["red"]}]
        self.assertGreaterEqual(len(red), 7, "red each time the word comes")

    def test_haze_sweep_in_the_drops_drawn_for_it(self):
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 4), n)

    def test_rainbow_only_at_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif show.is_program(c):
                    self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes}), 3, c.label)
        full = [c for c in self.bars(song.PEAK, song.PEAK_END) if c.kind == show.FRAME and len(COLOURS(c)) >= 4]
        self.assertGreaterEqual(len(full), 6)

    def test_variety(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertGreaterEqual(len({c.look for p in ("beam:", "haze:", "geo:", "reel:") for c in self.looks(p)}), 8)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for look in song.BUILTINS.values():
            c = self.looks(look)[0]
            held = self.plain[self.plain.index(c) + 1].at - c.at
            self.assertTrue(1.5 * song.BAR < held < 2.2 * song.BAR, look)

    def test_every_sung_line_gets_a_picture(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 73)
        self.assertEqual(starts, sorted(starts))
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.bar(74)])):
            lit = [c for c in self.plain if c.kind != show.BLACKOUT and start - .6 * song.BEAT <= c.at < end - .2]
            self.assertTrue(lit or any(song.bar(n) - .001 <= start <= song.bar(n + 2, .1) for n in song.BUILTINS), f"line {i + 1} from {song.where(start)}")

    def test_the_title_every_time_it_is_sung(self):
        titles = [c for c in self.looks("title") if c.at < song.bar(66)]
        self.assertEqual([int((c.at - song.BAR0) / song.BAR) for c in titles], [8, 9, 28, 29, 64, 65])
        self.assertEqual(len({c.label for c in titles}), 6, "never printed the same way twice")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, every in self.shows.items():
            for c in every:
                if getattr(c, "text", None) and c.cnf:
                    self.assertFalse(any(c.cnf[6:9]), f"{name}: {c.label}")

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, set(song.OWN_WORDS))
        self.assertEqual([c.text for c in self.looks("credit")], ["FRANK OCEAN", "EARL SWEATSHIRT"])
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertTrue(song.DURATION - 4 < self.plain[-1].at < song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        words = lambda every: [round(c.at, 3) for c in every if getattr(c, "text", None) and c.text not in song.OWN_WORDS]
        self.assertEqual(words(self.shows["made-up page"]), [round(song.bar(*at), 3) for at in sorted(song.VOCALS)])
        self.assertEqual(words(song.cues(PAGE)), [], "the real digests: no match")
        self.assertIn(len(words(song.cues())), (0, len(song.VOCALS)))
        for c in self.shows["made-up page"]:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=True).lower()])

    def test_the_page_changes_no_timing(self):
        for page in ("", PAGE, "one line", "[Verse 1]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual(song.score(page).missed, [])
            self.assertEqual([c.at for c in song.cues(page)], [c.at for c in self.plain])

    def test_limits(self):
        for name, every in self.shows.items():
            for a, b in zip(every, every[1:]):
                self.assertGreaterEqual(b.slack, .1, f"{name}: {song.where(b.at)} {b.label}")
                self.assertLess(a.at, b.at)
            for c in every:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            for label, late in late_openings(every):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
