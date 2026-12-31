"""Victory Lap: the grid, the start lamps and the drops, the counter running down, the pictures on their lines, the words, and the limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import motion as m
from shows.tracks import victory_lap as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: ((1,), hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731
words = lambda text: re.findall(r"[a-z0-9']+", text.lower())                                # noqa: E731


class VictoryLap(unittest.TestCase):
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

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def at(self, every, n):
        return next(c for c in every if abs(c.at - song.bar(n)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Victory Lap", "Fred again.., Skepta, PlaqueBoyMax", "music/victory-lap.mp3"))
        self.assertAlmostEqual(song.DURATION, 165.857, delta=.06)
        for n, t in [(-1, .028), (0, 1.742), (8, 15.456), (16, 29.171), (32, 56.599), (56, 97.742), (88, 152.599)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertAlmostEqual(song.bar(song.END), song.DURATION, delta=.05)

    def test_three_lamps_then_dark_on_the_shouts(self):
        """One lamp a beat, and nothing lit on beat 4: whatever else a lamps list does, that is what it says."""
        for n in song.LAMPS:
            cue = next(c for c in self.looks("lamps") if abs(c.at - song.bar(n)) < .001)
            steps = cue.scenes[1:] + cue.scenes[:1]            # a list starts at its second scene
            self.assertAlmostEqual(sum(s.seconds for s in steps), song.BAR, delta=.06)
            t, dark = 0, []
            for s in steps:
                dark += [round(t / song.BEAT, 1)] if s.group == "dots" else []
                t += s.seconds
            self.assertAlmostEqual(dark[0], 3, delta=.2, msg="lit for the three shouts, dark from beat 4")
            self.assertEqual(steps[-1].group, "dots")
        self.assertEqual(len(self.looks("lamps")), len(song.LAMPS))

    def test_every_drop_is_a_green_list_out_of_the_dark_on_the_bar_line(self):
        for name, every in self.shows.items():
            for n in song.DROPS:
                hit = self.at(every, n)
                before = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(hit.scenes[1].channels.get("color"), m.GREEN, f"{name}: bar {n}, the first step to play")
                if n - 1 in song.LAMPS:
                    self.assertIn("LAMPS", before.label)
                else:
                    self.assertEqual(before.kind, show.BLACKOUT)
                    self.assertGreaterEqual(hit.at - before.at, .9)

    def test_the_lap_board_counts_down(self):
        boards = [c for c in self.plain if "LAP BOARD" in c.label]
        self.assertEqual([c.text for c in boards], ["7", "6", "5", "4", "3", "2", "1"])
        for board, n in zip(boards, song.DROPS):
            self.assertTrue(0 < board.at - song.bar(n) < 2.6 * song.BAR, board.label)
        self.assertEqual(len({c.label.split(", ")[1] for c in boards}), 7, "never the same board twice")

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

    def test_no_size_pulse_and_no_scrolling_pictures(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion=None, **k: seen.append(motion or {}) or real(at, what, points, motion, **k)):
            song.score("")
        self.assertGreater(len(seen), 100)
        self.assertFalse([mo for mo in seen if mo.get(5)])
        for c in self.looks("icon:") + self.looks("board:") + self.looks("logo:"):
            self.assertFalse(any(c.cnf[9:11]), f"{c.label}: a picture tears where it wraps")

    def test_three_colours_until_the_peak(self):
        for every in self.shows.values():
            for c in every:
                before = c.at < song.bar(song.PEAK) - .001
                if before and c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif before and show.is_program(c) and c.scenes:
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if c.at >= song.bar(song.PEAK) and c.kind == show.FRAME and len(COLOURS(c)) >= 5])

    def test_the_first_eight_bars_are_beams(self):
        self.assertFalse(self.looks("icon:", -1, 8) + self.looks("title", -1, 8) + self.looks("logo:", -1, 8))
        self.assertGreaterEqual(len(self.looks("haze:", 0, 8) + self.looks("air:", 0, 8)), 8)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_title_is_there_when_it_is_sung_and_at_the_end(self):
        first, last = [c for c in self.plain if "THE TITLE" in c.label]
        self.assertEqual({first.text, last.text}, {song.WORD})
        self.assertAlmostEqual((first.at - song.bar(44)) / song.BEAT, 3, delta=.2)
        self.assertAlmostEqual(last.at, song.bar(95), delta=.001)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            self.assertTrue(-2.1 <= (c.at - song.bar(n, beat)) / song.BEAT <= 8, f"{song.where(c.at)} {c.label}, line {c.line}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if (getattr(cue, "text", None) or "roundel" in cue.label) and cue.cnf:         # the roundel has the year in it
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())
        page = words(song.lyrics_source())
        runs = {tuple(page[i:i + 4]) for i in range(len(page) - 3)}
        for every in self.shows.values():
            for c in every:
                label = words(c.label)
                self.assertFalse([i for i in range(len(label) - 3) if tuple(label[i:i + 4]) in runs], "a label quotes the page")

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        shown = [getattr(c, "text", None) for c in self.plain]
        for name in song.NAMES:
            self.assertIn(name, shown)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
