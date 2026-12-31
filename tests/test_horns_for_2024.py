"""Horns For 2024: the grid, the drops, the horns' own tune in the lists, the little horn's story, the projector's limits."""
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import horns_for_2024 as song
from tests.test_list_opening import late_openings


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class HornsFor2024(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.every = song.cues()

    def looks(self, prefix, first=-2, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Horns For 2024", "4am Kru", "music/horns-for-2024.mp3"))
        self.assertAlmostEqual(song.DURATION, 142.655, delta=.01)
        for n, t in [(0, .025), (8, 10.996), (24, 32.939), (48, 65.854), (72, 98.768), (96, 131.682), (104, 142.654)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = next(c for c in self.every if abs(c.at - song.bar(n)) < .001)
            dark = self.every[self.every.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_a_lyrics_page_changes_nothing(self):
        """There is none for this song; the show is complete without."""
        for page in ("", "one line\nand another"):
            self.assertEqual([(c.at, c.label) for c in song.cues(page)], [(c.at, c.label) for c in self.every])

    def test_projector_limits(self):
        for b in self.every[1:]:
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.every:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.every):
            self.assertLess(late, .55, label)

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score()
        self.assertGreater(len(seen), 50)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        self.assertFalse([c.label for c in self.every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")])

    def test_the_lists_play_the_horns_and_the_break(self):
        """Over a whole turn of the loop the steps change on the measured stabs and drums, nowhere else, and the accent is on the snares."""
        found = song.hits(24, 0, 8)
        self.assertEqual([b for b, _, _ in found], sorted({b for b, _ in song.RIFF} | set(song.KICKS) | set(song.SNARES)))
        self.assertEqual([b for b, _, snare in found if snare], list(song.SNARES))
        heights = {b: p for b, p, _ in found}
        for b, p in song.RIFF:
            self.assertEqual(heights[b], p)
        self.assertEqual([p for _, p, _ in song.hits(25, 0, 4)], [0, 0, 7, 12, 7, 12, 7], "an odd bar plays the second half")
        for c in self.looks("list:"):
            t = sum(s.seconds for s in c.scenes) / song.BEAT
            self.assertLess(abs(t - round(2 * t) / 2), .16, f"{c.label} keeps time")
        for n in (26, 74):
            cue = next(c for c in self.score.cues if abs(c.at - song.bar(n)) < .001)
            t, starts = 0.0, []
            for s in cue.scenes[1:] + cue.scenes[:1]:
                starts.append(t / song.BEAT)
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            for beat in starts:
                self.assertLess(min(abs(beat - b) for b, _, _ in found), .16)

    def test_three_colours_until_the_peak(self):
        for c in self.score.cues:
            if c.at >= song.bar(song.PEAK) - .001:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif getattr(c, "scenes", None):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.every if c.at >= song.bar(song.PEAK) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_fog_is_beams_only(self):
        self.assertGreaterEqual(len(self.looks("haze:", 40, 48)), 8)
        self.assertEqual(len(self.looks("", 40, 48)), len(self.looks("haze:", 40, 48)))

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 16), f"the drop at bar {n} has its haze sweep")

    def test_the_fanfare_grows(self):
        self.assertEqual([round((c.at - song.BAR0) / song.BAR) for c in self.looks("icon:raised_horns")], [25, 73, 97])

    def test_the_counter_turns_over_once_a_bar(self):
        years = self.looks("year")
        self.assertEqual([c.text for c in years], ["2024", "2025", "2026", "2027"])
        for i, c in enumerate(years):
            self.assertAlmostEqual(c.at, song.bar(64 + i), delta=.001)

    def test_horns_answer_the_voice(self):
        """Something blows (or wakes) within a beat of most of the voice's calls."""
        blown = [c for c in self.score.cues if c.kind == show.FRAME]
        met = [call for call in song.CALLS if any(-.01 <= (c.at - song.bar(*call)) / song.BEAT <= 1.5 for c in blown)]
        self.assertGreaterEqual(len(met), 8, met)

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                points = icons.icon(name, k, size=300)
                self.assertLessEqual(len(points), 70, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(points), 338, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        worded = [c for c in self.every if getattr(c, "text", None)]
        self.assertGreaterEqual(len(worded), 8)
        for cue in worded:
            self.assertFalse(any(cue.cnf[6:9]), cue.label)

    def test_no_misread_shapes(self):
        """The projector's star in a ring, its crossed star and its four-blade pinwheel stay out."""
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), {("arcs", motion.STAR_RING), ("lines", 36), ("lines", motion.PINWHEEL)}, c.label)
        self.assertNotIn("prog:animation_a:40", [name for name, _ in song.BUILTINS.values()], "that one is a ram")

    def test_credits_and_the_dark_at_the_end(self):
        texts = [getattr(c, "text", None) for c in self.score.cues]
        self.assertIn("4AM KRU", texts)
        self.assertIn("HORNS FOR 2024", texts)
        self.assertEqual(self.every[-1].kind, show.BLACKOUT)
        self.assertLess(self.every[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
