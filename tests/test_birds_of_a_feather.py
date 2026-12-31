"""BIRDS OF A FEATHER: the grid, the drops, the two birds on their lines, the words, the one rainbow, and the limits of the projector."""
import hashlib
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons
from shows.tracks import birds_of_a_feather as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class BirdsOfAFeather(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("BIRDS OF A FEATHER", "Billie Eilish", "music/birds-of-a-feather.mp3"))
        self.assertAlmostEqual(song.DURATION, 210.373, delta=.05)
        for n, t in [(0, .372), (10, 23.229), (18, 41.515), (34, 78.086), (58, 132.943), (66, 151.229), (90, 206.086)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertLess(song.bar(song.END), song.DURATION)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_the_first_flight_is_dark_and_then_whole_on_the_bar_line(self):
        for every in self.shows.values():
            cue = next(c for c in every if abs(c.at - song.bar(song.FLIGHT)) < .01)
            self.assertEqual(cue.kind, show.FRAME)
            lead = next(i for i, p in enumerate(cue.points) if p[2])
            self.assertGreaterEqual(lead / 125, .25)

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
        for every in self.shows.values():
            self.assertFalse([c.label for c in every if c.kind == show.FRAME and c.cnf and c.cnf[5]])

    def test_one_rainbow(self):
        """Three colours at most everywhere but bars 66-73; and there, all six."""
        for every in self.shows.values():
            for c in every:
                peak = song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001
                if not peak and c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif not peak and show.is_program(c) and getattr(c, "scenes", None) and "prog:" not in c.label:
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        full = [c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.PEAK_END) and c.kind == show.FRAME and len(COLOURS(c)) >= 5]
        self.assertGreaterEqual(len(full), 5)

    def test_red_and_gold_wait_for_the_golden_hour(self):
        warm = {art.COLORS["red"], art.COLORS["yellow"]}
        for c in self.plain:
            if c.kind == show.FRAME and COLOURS(c) & warm:
                n = (c.at - song.BAR0) / song.BAR + .001
                self.assertTrue(34 <= n < 42 or 66 <= n < 74, f"{song.where(c.at)} {c.label}")

    def test_the_breakdown_is_beams_alone(self):
        self.assertFalse(self.looks("icon:", 58, 66) + self.looks("title", 58, 66) + self.looks("logo", 58, 66) + self.looks("list:", 58, 66))
        self.assertGreaterEqual(len(self.looks("air:", 58, 66) + self.looks("haze:", 58, 66)), 8)
        for c in self.looks("air:", 58, 66) + self.looks("haze:", 58, 66):
            self.assertLessEqual(len(c.points), 40, c.label)

    def test_the_wings_grow_to_the_peak_and_fold_after_it(self):
        size = [(int((c.at - song.BAR0) / song.BAR + .001), int(c.label.split("WINGS, ")[1].split()[0])) for c in self.looks("wings") if "WINGS" in c.label]
        before, after = [n for b, n in size if b <= song.PEAK], [n for b, n in size if b > song.PEAK]
        self.assertEqual(before, [2, 3, 4, 5, 6])
        self.assertEqual(after, sorted(after, reverse=True))
        self.assertEqual(after[-1], 1)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len({c.look for c in self.looks("icon:")}), 25)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_every_line_has_its_picture(self):
        """Each sung line has something of its own on the wall within two bars of its first word, at most a beat and a half early."""
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        for c in near:
            n, beat = song.ONSETS[c.line]
            self.assertTrue(-1.5 <= (c.at - song.bar(n, beat)) / song.BEAT <= 9.5, f"{song.where(c.at)} {c.label}, line {c.line}")
        built_in = {24}                         # the parrot answers this one
        self.assertEqual(set(range(len(song.ONSETS))) - {c.line for c in near} - built_in, {31}, "line 31 is the riser")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None):
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")
                    self.assertTrue(110 <= cue.cnf[11] <= 130, f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())
        self.assertEqual(len([c for c in self.shows["made-up page"] if "its word" in c.label or getattr(c, "text", None) == "qxz"]), len(song.WORDS))

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_nothing_from_a_graveyard(self):
        used = {c.look for c in self.score.cues if getattr(c, "look", "").startswith("icon:")}
        self.assertFalse(used & {f"icon:{n}" for n in icons.ICONS if any(w in n for w in ("skull", "grave", "coffin", "ghost", "tomb", "bone"))})

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.CREDIT, labels)
        self.assertEqual(len([c for c in self.plain if "THE TITLE" in c.label]), 3)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
