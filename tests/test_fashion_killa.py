"""Fashion Killa: the grid, the thread, the drops, the words that may be shown, and the limits of the projector."""
import hashlib
import math
import unittest
from unittest.mock import patch
from pathlib import Path

from lightelf import art, show
from shows import icons, settings
from shows.tracks import fashion_killa as song
from tests.test_list_opening import late_openings

# A made-up page of the right length: nonsense, except one place, for a digest made up to match it.
SPOT = (36, 1.2)
PAGE = "\n".join(["Zkq - Fashion Killa", *["zkq qxz vwq qzx (vqx)"] * len(song.SUNG)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq", "vqx")
NAMES = {"FASHION KILLA", "A$AP ROCKY"}


class FashionKilla(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "VOCALS", {SPOT: (song.VOCALS[SPOT][0], -1, hashlib.sha256(b"qzx").hexdigest()[:12])}):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Fashion Killa", "A$AP Rocky", "music/fashion-killa.mp3"))
        self.assertAlmostEqual(song.DURATION, 236.28, delta=1.5)
        self.assertEqual(song.BPM, 70)
        for n, t in [(0, .138), (4, 13.852), (24, 82.424), (36, 123.567), (44, 150.995), (52, 178.424), (60, 205.852), (68, 233.281)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (4, 24, 36, 44, 52, 57))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertTrue(.5 < hit.at - dark.at < 1.5 * song.BEAT + .01, hit.at - dark.at)

    def test_rainbow_only_at_the_peak(self):
        full = 0
        for c in self.plain:
            hues = len({p[2] for p in c.points if p[2]}) if c.kind == show.FRAME else 0
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001:
                full += hues >= 5
                continue
            self.assertLessEqual(hues, 3, c.label)
            if show.is_program(c) and not c.look.startswith("prog:"):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels["color"] for s in c.scenes if "color" in s.channels}), 3, c.label)
        self.assertGreaterEqual(full, 10)
        self.assertFalse([c for c in self.bars(56, 57) if c.points and len({p[2] for p in c.points if p[2]}) > 3], "the breath is plain")

    def test_a_garment_is_one_line(self):
        for name, path in song.PATHS.items():
            self.assertLessEqual(max(abs(v) for p in path for v in p), 100, name)
            whole = sum(math.dist(p, q) for p, q in zip(path, path[1:]))
            for share in (.42, .74):
                part = song.cut(path, 0, share)
                self.assertAlmostEqual(sum(math.dist(p, q) for p, q in zip(part, part[1:])), share * whole, delta=.5, msg=name)
                self.assertEqual(part[0], path[0], name)

    def test_the_thread_leaves_at_the_height_it_comes_in(self):
        s = song.Score([])
        ends = [s.heights() for _ in range(20)]
        for (_, out), (into, _) in zip(ends, ends[1:]):
            self.assertEqual(out, into)

    def test_a_garment_a_hook_sewn_then_unpicked(self):
        for first, name in ((4, "dress"), (8, "jacket"), (24, "coat")):
            got = [c.label for c in self.bars(first, first + 4) if getattr(c, "look", "") == f"sewn:{name}"]
            self.assertEqual(len(got), 3)
            self.assertTrue("42%" in got[0] and "74%" in got[1] and "finished" in got[2], got)
        undone = [c.label for c in self.bars(60, 63) if getattr(c, "look", "") == "sewn:gown"]
        self.assertEqual([("unpicked" in x) for x in undone], [False, True, True])

    def test_the_title_is_never_set_the_same_way_twice_running(self):
        titles = [c for c in self.plain if getattr(c, "text", None) == "FASHION KILLA"]
        self.assertEqual([round((c.at - song.BAR0) / song.BAR, 3) for c in titles], [7, 11, 27, 31, 47, 63])
        self.assertEqual(len({str(c.points) for c in titles}), 6)

    def test_the_loom_is_eight_bars_of_beams(self):
        cues = [c for c in self.bars(*song.LOOM) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(cues), 18)
        for c in cues:
            self.assertTrue(c.look.startswith(("haze:", "hits", "title", "riser")), c.look)
        self.assertGreaterEqual(sum(c.look == "haze:loom" for c in cues), 10)
        for n in (48, 49, 50):
            self.assertEqual(len(self.bars(n, n + 1)), 4, "one change a beat")

    def test_the_six_hits_are_never_the_same_twice_running(self):
        lists = [str(song.six_hits(k, (0, 32, 112))) for k in range(9)]
        self.assertEqual(len(set(lists)), 9)
        for k in range(9):
            self.assertAlmostEqual(sum(s.seconds for s in song.six_hits(k, (0, 32, 112))), song.BAR, delta=.5)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 8)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for n, name in song.BUILTINS.items():
            c = self.at(n)
            self.assertEqual(c.look, name)
            self.assertAlmostEqual(self.plain[self.plain.index(c) + 1].at - c.at, 2 * song.BAR, places=3)

    def test_every_sung_line_gets_its_picture(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 66)
        self.assertEqual(starts, sorted(starts))
        builtin = [(song.bar(n), song.bar(n + 2)) for n in song.BUILTINS]
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.DURATION])):
            if end - start < song.BEAT or any(a <= start + song.BEAT and end <= b + .01 for a, b in builtin):
                continue
            lit = [c for c in self.plain if c.kind != show.BLACKOUT and start <= c.at < end + .5 * song.BEAT]
            self.assertTrue(lit, f"line {i + 1} from {song.where(start)}")

    def test_real_dark_at_the_end_of_that_line(self):
        dark = self.at(*song.LEFT_DARK)
        self.assertEqual(dark.kind, show.BLACKOUT)
        self.assertGreater(self.plain[self.plain.index(dark) + 1].at - dark.at, song.BEAT)

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for c in [*self.plain, *self.paged, *song.cues()]:
            if getattr(c, "text", None) and c.cnf:
                self.assertFalse(any(c.cnf[6:11]), c.label)
                self.assertTrue(110 <= c.cnf[11] <= 130, c.label)

    def test_with_drums_the_garments_turn(self):
        for first, end in ((4, 23), (24, 32), (36, 43), (52, 56), (57, 60)):
            for c in self.bars(first, end):
                if getattr(c, "look", "").startswith("sewn:"):
                    self.assertTrue(any(v >= 170 for v in c.cnf[6:9]), c.label)

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, NAMES)
        self.assertEqual(set(song.OWN_WORDS), NAMES)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertTrue(song.DURATION - 3 < self.plain[-1].at < song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(*SPOT), 3), "QZX")])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)      # the real digests: no match
        for text in [c.label.lower() for c in self.paged] + [song.slot_report(PAGE, words=w).lower() for w in (False, True)]:
            self.assertFalse([w for w in NONSENSE if w in text], text[:80])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
        self.assertIn(len(shown), (0, len(song.VOCALS)))
        self.assertEqual(len(shown), len(set(shown)))

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged, song.cues()):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), min(160, art.DRAW_POINT_BUDGET))
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 2 * song.BAR + .01)

    def test_lists_open_on_time(self):
        for label, late in late_openings(self.plain):
            self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)      # the shared kit's limit
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
