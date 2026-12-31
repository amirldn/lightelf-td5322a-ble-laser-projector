"""I Wonder: the grid, the sung title, the five stars, the drops, the pictures on their lines, the words, and the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows.tracks import i_wonder as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class IWonder(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain}
        with patch.object(song, "WORDS", MADE_UP):
            cls.shows["made-up page"] = song.cues(PAGE)
            cls.missed_paged = song.score(PAGE).missed
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=0, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("I Wonder", "Kanye West", "music/i-wonder.mp3"))
        self.assertAlmostEqual(song.DURATION, 243.440, delta=.05)
        for n, t in [(0, .048), (14, 35.162), (38, 95.358), (62, 155.554), (70, 175.619), (78, 195.685), (95, 238.324)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.005)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])
        self.assertEqual(self.missed_paged, [])
        self.assertEqual(song.score().missed, [])

    def test_projector_limits(self):
        for name, every in self.shows.items():
            for a, b in zip(every, every[1:]):
                self.assertGreaterEqual(b.slack, .1, f"{name}: {song.where(b.at)} {b.label}")
            for c in every:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
            for label, late in late_openings(every):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion=None, **k: seen.append(motion or {}) or real(at, what, points, motion, **k)):
            song.score("")
        self.assertGreater(len(seen), 80)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_every_colour_only_at_the_peak(self):
        for every in self.shows.values():
            for c in every:
                peak = song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001
                if not peak and c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif not peak and show.is_program(c) and c.scenes:
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.looks("", song.PEAK, song.PEAK_END) if c.kind == show.FRAME and len(COLOURS(c)) >= 5]), 5)

    def test_eight_bars_of_beams_without_a_picture(self):
        first, end = song.HAZE
        self.assertGreaterEqual(end - first, 8)
        for prefix in ("icon:", "sky:", "logo:", "prog:", "title", "credit"):
            self.assertFalse(self.looks(prefix, first, end), prefix)
        self.assertGreaterEqual(len(self.looks("haze:", first, end)), 8)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_sung_title_is_answered_on_its_vowel_and_never_the_same_way(self):
        answers = [c for c in self.score.cues if getattr(c, "look", "") in {f"sky:{how}" for how in song.SKY.values()}]
        self.assertEqual(len(answers), len(song.SKY))
        self.assertEqual(len({c.label for c in answers}), len(answers))
        for c in answers:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT, 4)
            self.assertEqual(n % 4, 1, c.label)
            self.assertAlmostEqual(beat, song.SUNG, delta=.01, msg=c.label)
        self.assertGreaterEqual(len([c for c in answers if getattr(c, "text", None) == song.WORD]), 6)

    def test_the_m_turned_over_is_the_w(self):
        self.assertEqual({(-x, -y) for x, y in song.SEEN}, set(song.W_STARS))
        heights = [y for _, y in sorted(song.W_STARS)]
        self.assertTrue(heights[0] > heights[1] < heights[2] > heights[3] < heights[4], "five stars in a W")
        joined = [sum(len(run) - 1 for run in song.JOINS[song.SKY[n]]) for n in (5, 9, 21, 29)]
        self.assertEqual(joined, sorted(set(joined)), "each guess joins more of them up")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 70)
        for c in near:
            n, beat = song.ONSETS[c.line]
            self.assertTrue(-2.1 <= (c.at - song.bar(n, beat)) / song.BEAT <= 8, f"{song.where(c.at)} {c.label}, line {c.line}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            seen = [cue for cue in cues if getattr(cue, "text", None)]
            self.assertGreater(len(seen), 8, name)
            for cue in seen:
                self.assertFalse(any((cue.cnf or [0] * 12)[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())
        real = song.score()
        for lent in filter(None, map(real.said, song.WORDS)):
            self.assertFalse([1 for c in real.cues if re.search(rf"\b{lent.lower()}\b", c.label.lower())], "a label gives away a word of the page")

    def test_only_the_expected_word_is_ever_lent(self):
        self.assertEqual([c for c in song.score(PAGE).cues if "and its word" in c.label], [], "another page lends nothing")

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.CREDIT, labels)
        self.assertTrue(self.looks("title", 90))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
