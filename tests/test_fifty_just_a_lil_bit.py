"""Just A Lil Bit: the grid, the sung words, the eighths each hook moves by, the drops, the haze, the page, and the limits of the projector."""
import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows.tracks import fifty_just_a_lil_bit as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["qxz zkq qxz vwq qxz"] * len(song.ONSETS)])
MADE_UP = {line: (n, hashlib.sha256(b"qxz").hexdigest()[:12]) for line, (n, _) in song.WORDS.items()}
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731
words_of = lambda text: re.findall(r"[a-z0-9']+", text.lower())                            # noqa: E731


class JustALilBit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain}
        with patch.object(song, "WORDS", MADE_UP):
            cls.paged = song.score(PAGE)
            cls.shows["made-up page"] = song.cues(PAGE)
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=0, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Just A Lil Bit", "50 Cent", "music/fifty-just-a-lil-bit.mp3"))
        self.assertAlmostEqual(song.DURATION, 237.707, delta=.05)
        for n, t in [(0, .140), (16, 39.768), (40, 99.211), (64, 158.654), (88, 218.097)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.005)
        self.assertEqual(len(song.ONSETS), 73)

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
        self.assertEqual(self.paged.missed, [])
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
        self.assertGreater(len(seen), 100)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_six_colours_only_at_the_peak(self):
        for every in self.shows.values():
            for c in every:
                peak = song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001
                if not peak and c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif not peak and show.is_program(c) and c.scenes and "prog:" not in c.label:
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.PEAK_END) and c.kind == show.FRAME and len(COLOURS(c)) >= 5]), 4)

    def test_eight_bars_of_haze_and_nothing_else(self):
        inside = [c for c in self.score.cues if song.bar(56) <= c.at < song.bar(64) - .001 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(self.looks("haze:", 56, 64)), 6)
        self.assertEqual([c.label for c in inside if not c.look.startswith(("haze:", "list:", "riser"))], [])
        answers = [c.at for c in self.looks("list:answer", 56, 59)]
        for n, at in zip((56, 57, 58), answers, strict=True):
            self.assertAlmostEqual(at, song.bar(n, song.ANSWER), delta=.001)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual(len(self.looks("logo:")), len({c.look for c in self.looks("logo:")}), "no logo look twice")
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_every_hook_moves_an_eighth_on_the_sung_words(self):
        for first in song.HOOKS:
            for n in range(first, first + 8):
                self.assertTrue([c for c in self.plain if abs(c.at - song.bar(n, song.SUNG)) < .001], f"bar {n}")
        eighths = [int(re.search(r"(\d) eighths", c.label)[1]) for c in self.plain if re.search(r"^The snake, \d eighths", c.label)]
        self.assertEqual(eighths, [1, 3, 5, 7, 8])
        lit = [int(re.search(r"(\d) still lit", c.label)[1]) for c in self.plain if "still lit" in c.label]
        self.assertEqual(lit, [7, 6, 5, 4, 3, 2, 1, 0])

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        for c in near:
            n, beat = song.ONSETS[c.line]
            self.assertTrue(-1.1 <= (c.at - song.bar(n, beat)) / song.BEAT <= 6, f"{song.where(c.at)} {c.label}, line {c.line}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, score in (("no page", self.score), ("made-up page", self.paged)):
            lettered = [c for c in score.cues if getattr(c, "text", None)]
            self.assertGreater(len(lettered), 12)
            for cue in lettered:
                self.assertFalse(any(cue.cnf[6:11]), f"{name}: {cue.label}")

    def test_the_pages_words_show_only_when_the_page_agrees(self):
        self.assertEqual(len([c for c in self.paged.cues if getattr(c, "text", None) == "QXZ"]), len(song.WORDS))
        self.assertFalse([c for c in song.score(PAGE).cues if getattr(c, "text", None) == "QXZ"], "another page's words stay on the page")

    def test_no_words_from_the_page_in_labels(self):
        for word in ("qxz", "zkq", "vwq"):
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

    @unittest.skipUnless(song.LYRICS_FILE.is_file(), "no lyrics page here")
    def test_nothing_written_here_quotes_the_page(self):
        page = words_of(song.LYRICS_FILE.read_text())
        runs = {tuple(page[i:i + 4]) for i in range(len(page) - 3)}
        title = tuple(words_of(song.TITLE))
        for text in (Path(song.__file__).read_text(), Path(__file__).read_text(), *[c.label for c in song.cues()]):
            said = words_of(text)
            found = {tuple(said[i:i + 4]) for i in range(len(said) - 3)} & runs - {title}
            self.assertEqual(len(found), 0, "a run of four words from the page")

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn("50 CENT", labels)
        self.assertIn("JUST A LIL BIT", labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
