"""Money Trees: the grid, the tree's day, the drops, the words that may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import money_trees as song
from tests.test_list_opening import late_openings

# A made-up page of the right length: nonsense, except one place, for a digest made up to match it.
PAGE = "\n".join(["Zkq - Money Trees", *["zkq qxz vwq qzx"] * song.VOCALS[(27, 2.75)][0], *["[Any]", "qzx (vqx) zxq"] * 90])
NONSENSE = ("zkq", "qxz", "qzx", "zxq", "vwq", "vqx")
NAMES = {"KENDRICK LAMAR", "JAY ROCK", "MONEY TREES"}


class MoneyTrees(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        line, _, _ = song.VOCALS[(27, 2.75)]
        cls.made_up = {(27, 2.75): (line, -1, hashlib.sha256(b"qzx").hexdigest()[:12])}
        with patch.object(song, "VOCALS", cls.made_up):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def in_rainbow(self, c):
        return song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Money Trees", "Kendrick Lamar, Jay Rock", "music/money-trees.mp3"))
        self.assertAlmostEqual(song.DURATION, 386.906, delta=1.5)
        self.assertEqual(song.BPM, 72)
        for n, t in [(0, .06), (8, 26.727), (32, 106.727), (56, 186.727), (88, 293.393), (96, 320.06), (104, 346.727)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (8, 32, 56, 88, 96))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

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

    def test_the_tree_has_its_day(self):
        trees = [c for c in self.plain if getattr(c, "stage", None)]
        self.assertGreaterEqual(len(trees), 20)
        order = [song.STAGES.index(c.stage) for c in trees]
        self.assertEqual(order[:3], sorted(order[:3]))
        for first, end, stage in [(8, 24, "in leaf"), (24, 32, "the shade"), (64, 72, "in the wind"), (80, 88, "in the storm"), (92, 95, "bare"), (95, 96, "the shade"),
                                  (96, 104, "rainbow, and the sleeper up"), (104, 116, "night: one new leaf")]:
            self.assertEqual([c.stage for c in self.bars(first, end) if getattr(c, "stage", None)][-1], stage)
        self.assertEqual({c.stage for c in trees} | {"seed", "seed split"}, set(song.STAGES))
        looks = [c.look for c in self.plain if hasattr(c, "look")]
        self.assertGreaterEqual(looks.count("tree"), 24)
        # it stands there while the loop holds its breath
        for n in song.BREATHS:
            self.assertTrue(any(getattr(c, "look", "") == "tree" for c in self.bars(n, n + 1)), n)

    def test_first_eight_bars_are_haze(self):
        looks = [getattr(c, "look", "") for c in self.bars(0, 8) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(looks), 14)
        self.assertTrue(all(x.startswith(("haze:", "reel:", "beam:")) for x in looks), looks)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 8)
        for n, name in song.BUILTINS.items():
            c = self.at(n)
            self.assertEqual(c.look, name)
            self.assertAlmostEqual(self.plain[self.plain.index(c) + 1].at - c.at, 2 * song.BAR, places=3)
        self.assertGreaterEqual(len(song.BUILTINS), 2)

    def test_drops_change_every_half_bar(self):
        for n in (32, 56, 96):
            counts = [len(self.bars(b, b + 1)) for b in range(n, n + 8)]
            self.assertGreaterEqual(min(counts), 1, counts)          # one only where the refrain's last picture is held
            self.assertLessEqual(counts.count(1), 1, counts)
            self.assertGreaterEqual(sum(counts), 20, counts)

    def test_credits_then_dark(self):
        shown = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(shown, NAMES)
        self.assertTrue(set(song.OWN_WORDS) == NAMES)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)
        self.assertGreater(self.plain[-1].at, song.DURATION - 3)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(27, 2.75), 3), "QZX")])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)      # the real digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_every_word_has_its_picture_waiting(self):
        for n, beat in song.VOCALS:
            self.assertTrue(self.at(n, beat).look.startswith("icon:"), (n, beat))

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
        self.assertIn(len(shown), (0, len(song.VOCALS)))
        self.assertEqual(len(shown), len(set(shown)))

    def test_every_sung_line_gets_its_picture(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 88)
        self.assertEqual(starts, sorted(starts))
        builtin = [(song.bar(n), song.bar(n + 2)) for n in song.BUILTINS]
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.bar(104)])):
            if any(a <= start + song.BEAT and end <= b + 2 * song.BEAT for a, b in builtin):
                continue                                                   # the projector's own drawing has these two bars
            pictures = [c for c in self.plain if c.kind == show.FRAME and start - .6 * song.BEAT <= c.at < end - .2]
            self.assertTrue(pictures, f"line {i + 1} from {song.where(start)}")

    def test_the_tree_lands_on_its_own_line(self):
        for n, beat in zip(song.TITLE_LINE, (3.2, 3.2, 3.2)):
            tree = self.at(n, beat)
            self.assertEqual(tree.look, "tree")
            i = self.plain.index(tree)
            self.assertGreater(self.plain[i + 1].at - tree.at, 2 * song.BEAT, "left up to be seen")

    def test_the_bridge_answers_each_line_twice(self):
        for n in range(72, 80):
            before = [c for c in self.plain if song.bar(n - 1, 3) - .01 <= c.at < song.bar(n, 1)]
            self.assertTrue(any(c.kind == show.FRAME for c in before), n)
            self.assertEqual([self.at(n, beat).look for beat in (1, 2)], ["shout", "shout"])

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), art.DRAW_POINT_BUDGET)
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

    def test_the_tree_is_not_a_shared_icon(self):
        self.assertNotIn("money_tree", icons.ICONS)
        for k, stage in enumerate(song.STAGES):
            points = song.tree(stage, ("white", "yellow", "green", "blue"))
            self.assertLessEqual(len(points), 140, stage)
            self.assertLessEqual(art.frame_bounds(points), 340, stage)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)      # the shared kit's limit
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_the_mark_is_the_real_artwork(self):
        if not (Path(settings.LOGO_DIR) / settings.LOGO_MARK).is_file():
            self.skipTest("the artwork is private")
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            placeholder = song.cues("")
        for real, stand_in in zip(self.plain, placeholder):
            if getattr(real, "look", "").startswith("logo:"):
                self.assertNotEqual(real.points, stand_in.points, real.label)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
