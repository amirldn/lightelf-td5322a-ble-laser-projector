"""Ups and Downs: the grid, the drops, the lift's floors, the bass the lists play, the pictures on their phrases, the projector's limits."""
import unittest

from lightelf import art, show
from shows import icons
from shows.tracks import ups_and_downs as song
from tests.test_list_opening import late_openings


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class UpsAndDowns(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.cues = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Ups and Downs", "Tesla Jnr", "music/ups-and-downs.mp3"))
        self.assertAlmostEqual(song.DURATION, 180.435, delta=.01)
        for n, t in [(0, .004), (12, 29.695), (24, 59.385), (36, 89.076), (48, 118.767), (60, 148.458), (72, 178.148)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_its_beat(self):
        for n in song.DROPS:
            hit = next(c for c in self.cues if abs(c.at - song.bar(n)) < .001)
            dark = self.cues[self.cues.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_projector_limits(self):
        for b in self.cues[1:]:
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.cues:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.cues):
            self.assertLess(late, .55, label)

    def test_no_size_pulse_and_nothing_slides(self):
        """A size pulse is caught as a dot when the frame is replaced; a sliding frame tears where it wraps."""
        frames = [c for c in self.cues if c.kind == show.FRAME]
        self.assertGreater(len(frames), 70)
        self.assertFalse([c.label for c in frames if c.cnf and (c.cnf[5] or c.cnf[9] or c.cnf[10])])

    def test_words_and_numbers_never_turn_over(self):
        lettered = [c for c in self.cues if getattr(c, "text", None)]
        self.assertGreater(len(lettered), 18)
        for c in lettered:
            self.assertFalse(any(c.cnf[6:9]), c.label)

    def test_the_lift_goes_up_and_down_higher_every_time_and_then_home(self):
        floors = [(int(c.look.split(":")[1]), "going up" in c.label) for c in self.looks("floor:")]
        self.assertEqual([n for n, _ in floors], [0, 3, 1, 5, 2, 7, 4, 8, 6, 9, 3, 2, 1, 0])
        ride = floors[:10]
        for (a, _), (b, up) in zip(ride, ride[1:]):
            self.assertEqual(b > a, up, "the arrow tells the truth")
        self.assertFalse(any(up for _, up in floors[10:]))

    def test_the_lists_play_the_bass_and_the_stabs(self):
        self.assertEqual([b for b, w in song.hits(64, 0, 4) if w == song.LOW], [0, 1.5, 3])
        self.assertEqual([b for b, w in song.hits(65, 0, 4) if w == song.LOW], [], "the second bar of the round has no bass")
        self.assertEqual([b for b, w in song.hits(66, 0, 4) if w == song.LOW], [0, 1.5])
        self.assertEqual([b for b, w in song.hits(65, 0, 4) if w == song.CLAP], [1, 3])
        self.assertEqual([b for b, w in song.hits(9, .75, 2) if w == song.STAB], [0, .75, 1.25, 1.5])
        for c in self.looks("list:"):
            self.assertLess(abs(sum(s.seconds for s in c.scenes) / song.BEAT - 1.9), .55, c.label)

    def test_the_bar_without_bass_hangs_on_a_picture(self):
        for a, b in song.HEAVY:
            for n in range(a, min(b, 68)):
                if n % 4 == 1:
                    self.assertFalse(self.looks("list:", n, n + 1), f"bar {n}")
                    self.assertTrue([c for c in self.score.cues if song.bar(n) <= c.at < song.bar(n + 1) and c.kind == show.FRAME] or n in song.BUILTINS, f"bar {n}")

    def test_pictures_come_with_the_voice(self):
        sung = [c for c in self.score.cues if getattr(c, "sung", False)]
        self.assertGreater(len(sung), 35)
        for c in sung:
            near = min(abs(c.at - song.bar(*p)) for p in song.PHRASES) / song.BEAT
            self.assertLessEqual(near, .5, f"{song.where(c.at)} {c.label}: {near:.2f} beats off")

    def test_hook_pictures_land_on_the_top_note(self):
        self.assertEqual(max(song.TUNE[:6], key=lambda p: p[1])[0], song.TOP)
        for n in (12, 14, 15, 36, 38, 60, 62):
            self.assertTrue([c for c in self.score.cues if abs(c.at - song.bar(n, song.TOP)) < .001 and c.kind == show.FRAME], f"bar {n}")

    def test_three_colours_but_for_the_peak(self):
        for c in self.score.cues:
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(colours(c), {art.COLORS[x] for x in song.RBW}, c.label)
            elif getattr(c, "scenes", None):
                self.assertLessEqual({s.channels.get("color") for s in c.scenes} - {None}, {song.R, song.B, song.W}, c.label)
        self.assertTrue([c for c in self.cues if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_shaft_is_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 0, 7.5) + self.looks("logo:", 0, 7.5) + self.looks("floor:", 0, 7.5))
        self.assertEqual(len(self.looks("title:", 0, 7.5)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 0, 7.5)), 9)
        for n in range(7):
            self.assertTrue([c for c in self.score.cues if abs(c.at - song.bar(n, 2)) < .2], f"the knock in bar {n}")

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        titles = self.looks("title:")
        self.assertEqual(len({c.look for c in titles}), len(titles), "never printed the same way twice")
        self.assertGreaterEqual(len(titles), 5)
        pictures = [c.look for c in self.looks("icon:") if not song.PEAK <= (c.at - song.BAR0) / song.BAR < song.CALM]
        self.assertEqual(len(set(pictures)), len(pictures), "outside the peak no picture comes back unchanged")
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 375, f"{name} {k}")

    def test_builds_the_same_with_or_without_a_page(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("")], [(c.at, c.label) for c in song.cues("a page\nof something")])

    def test_credit_and_the_dark_at_the_end(self):
        self.assertTrue([c for c in self.cues if getattr(c, "text", None) == song.MAKER])
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
