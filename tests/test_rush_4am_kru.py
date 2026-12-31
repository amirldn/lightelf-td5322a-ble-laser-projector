"""Rush: the grid, the drops, the break the lists play, the phrase tops, the slope, the title, the words, the projector's limits."""
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import rush_4am_kru as song
from tests.test_list_opening import late_openings


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Rush(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.cues = song.cues()

    def looks(self, prefix, first=-2, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Rush", "4am Kru, Layla Sibelle", "music/rush-4am-kru.mp3"))
        self.assertAlmostEqual(song.DURATION, 199.712, delta=.01)
        for n, t in [(0, .020), (32, 46.565), (40, 58.202), (75, 109.111), (104, 151.293), (136, 197.838)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = next(c for c in self.cues if abs(c.at - song.bar(n)) < .001)
            dark = self.cues[self.cues.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_builds_the_same_with_or_without_a_page(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("a page\nof something")], [(c.at, c.label) for c in song.cues("")])

    def test_projector_limits(self):
        for b in self.cues[1:]:
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.cues:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.cues):
            self.assertLess(late, .55, label)

    def test_a_second_of_calm_after_a_built_in_animation(self):
        """A frame sent straight after one is lost (docs/FINDINGS.md): a dark or a list comes first, or it stays up well over a second."""
        for a, b in zip(self.cues, self.cues[1:]):
            if getattr(a, "look", "").startswith("prog:animation"):
                self.assertTrue(show.is_program(b) or b.kind == show.BLACKOUT, b.label)
                self.assertGreater(b.at - a.at, 2)

    def test_words_never_turn_over(self):
        for c in self.cues:
            if c.kind == show.FRAME and c.cnf:
                self.assertFalse(c.cnf[5], "no size pulse: " + c.label)
                if getattr(c, "text", None):
                    self.assertFalse(any(c.cnf[6:9]), c.label)
                    self.assertLessEqual(max(c.cnf[11:]), 130, c.label)

    def test_only_straight_haze_lines_scroll(self):
        """A picture or a curve tears where it wraps; a bare line does not."""
        straight = {"haze:light_sheet_sweep", "haze:harp_sweep", "haze:scanning_wall", "haze:ladder_climb"}
        scrolling = {c.look for c in self.score.cues if c.cnf and any(c.cnf[9:11])}
        self.assertLessEqual(scrolling, straight)

    def test_the_lists_play_the_break(self):
        """Every step of a list starts on a measured hit, and the snares have the second colour."""
        for n in (0, 1):
            scenes = song.broken(lambda i: motion.spec(motion.RING, color=song.CY), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4, True)
            t = 0.0
            for s in scenes[1:] + scenes[:1]:
                beat = t / song.BEAT + 4 * n
                near = min((*song.KICKS, *song.SNARES, *song.GHOSTS), key=lambda h: abs(h - beat))
                self.assertLess(abs(near - beat), .15)
                self.assertEqual(s.channels["color"] == song.W, near in song.SNARES)
                t += s.seconds
            self.assertAlmostEqual(t, song.BAR, delta=.06)

    def test_three_colours_but_for_the_peak(self):
        for c in self.cues:
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif getattr(c, "scenes", None) and not getattr(c, "look", "").startswith("prog:"):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.cues if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 6)

    def test_haze_leads_the_stabs(self):
        self.assertFalse(self.looks("icon:", 24, 32) + self.looks("logo:", 24, 32) + self.looks("title:", 24, 32))
        self.assertGreaterEqual(len(self.looks("haze:", 24, 32)), 6)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)

    def test_the_river_gets_steeper_and_comes_level(self):
        self.assertEqual([c.label[:7] for c in self.looks("icon:river_slope")], [f"SLOPE {k}" for k in range(6)])

    def test_the_title_is_never_drawn_the_same_way_twice(self):
        self.assertEqual([c.look for c in self.looks("title:")], [f"title:{k}" for k in range(6)])

    def test_the_verse_pictures_stand_on_the_phrase_tops(self):
        """In bars 8-23 every phrase top has a new look on it within a beat."""
        for n, beat in song.PEAKS:
            if 10 <= n < 24:
                self.assertTrue([c for c in self.cues if -.01 <= (c.at - song.bar(n, beat)) / song.BEAT <= 1], n)

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_left_out_shapes(self):
        used = {(s.group, s.picture) for c in self.score.cues for s in getattr(c, "scenes", None) or ()}
        self.assertNotIn(("lines", motion.PINWHEEL), used)
        self.assertNotIn(("arcs", motion.STAR_RING), used)

    def test_credits_and_the_dark_at_the_end(self):
        up = {c.text: b.at - c.at for c, b in zip(self.cues, self.cues[1:]) if getattr(c, "text", None)}
        self.assertGreater(up[song.MAKER], 2 * song.BAR - .1)
        self.assertGreater(up[song.SINGER], 2 * song.BAR - .1)
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
