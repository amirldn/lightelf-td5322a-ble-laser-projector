"""Goldie: the grid, the drops, the lights going off on the word, the pictures on their lines, the wire, the words, and the limits of the projector."""
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons
from shows.tracks import goldie as song
from tests.test_list_opening import late_openings

# A made-up page of the right length.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class Goldie(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain, "made-up page": song.cues(PAGE)}
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-9, end=99):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Goldie", "A$AP Rocky", "music/goldie.mp3"))
        self.assertAlmostEqual(song.DURATION, 192.067, delta=.05)
        for n, t in [(0, 3.017), (8, 26.432), (24, 73.261), (32, 96.676), (40, 120.090), (48, 143.505), (56, 166.919)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertLess(song.bar(song.END), song.DURATION)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT)

    def test_the_lights_go_off_on_the_word_at_the_end_of_every_hook(self):
        """On the word, or up to 0.2 s before it where the drop's list needs the time to be sent."""
        for n in (7, 31, 55):
            off = [(c.at - song.bar(n, song.POP)) / song.BEAT for c in self.plain if c.kind == show.BLACKOUT and song.bar(n) < c.at < song.bar(n + 1)]
            self.assertEqual(len(off), 1)
            self.assertTrue(-.2 / song.BEAT - .001 < off[0] < .001, f"bar {n}: {off[0]:.2f} beats")

    def test_the_lists_sit_on_the_kick_drum(self):
        """Verse lists that open on a bar line light up on the measured kicks, to the tenth of a second the projector counts in."""
        scenes = song.struck(song.pour(0, 0), 0, 4, song.VERSE)
        scenes = scenes[1:] + scenes[:1]                                   # a list starts at its second scene
        t, lit = 0.0, []
        for s in scenes:
            if s.group != "dots":
                lit.append(t)
            t += s.seconds
        for got, sixteenth in zip(lit, song.VERSE, strict=True):
            self.assertAlmostEqual(got, sixteenth * song.BEAT / 4, delta=.051)
        self.assertAlmostEqual(t, song.BAR, delta=.051)

    def test_nothing_is_left_out(self):
        for page in ("", PAGE, None):
            self.assertEqual(song.score(page).missed, [])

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

    def test_no_size_pulse_and_nothing_scrolls(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion=None, **k: seen.append((what, motion or {})) or real(at, what, points, motion, **k)):
            song.score("")
        self.assertGreater(len(seen), 60)
        self.assertFalse([what for what, mo in seen if mo.get(5)])
        self.assertFalse([what for what, mo in seen if (mo.get(9) or mo.get(10)) and "haze:" not in what])

    def test_one_metal_until_the_peak_and_after_it(self):
        for every in self.shows.values():
            for c in every:
                peak = song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001
                if not peak and c.kind == show.FRAME:
                    self.assertLessEqual(COLOURS(c), {art.COLORS[x] for x in ("yellow", "white", "red")}, c.label)
                elif not peak and show.is_program(c) and c.scenes and not c.look.startswith("prog:"):
                    self.assertLessEqual({s.channels.get("color") for s in c.scenes if s.group != "dots"}, {song.W, song.Y, song.R}, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if c.kind == show.FRAME and len(COLOURS(c)) >= 5]), 4)

    def test_hook_two_is_beams_only(self):
        inside = [c for c in self.score.cues if song.bar(24) - .001 <= c.at < song.bar(32) - .001 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(inside), 12)
        self.assertEqual(len(self.looks("haze:", 24, 32)) + len(self.looks("list:wire", 24, 32)), len(inside))
        self.assertFalse([c for c in inside if getattr(c, "text", None)])

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        self.assertEqual(song.HAZE_DROPS, (40,))
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_title_is_never_printed_the_same_way_twice(self):
        titles = [c.label for c in self.plain if "THE TITLE" in c.label]
        self.assertEqual((len(titles), len(set(titles))), (4, 4))

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 60)
        for c in near:
            n, beat = song.ONSETS[c.line]
            self.assertTrue(0 <= (c.at - song.bar(n, beat)) / song.BEAT <= 4.3, f"{song.where(c.at)} {c.label}, line {c.line}")
        beams_only = set(range(25, 33))
        self.assertEqual(set(range(len(song.ONSETS))) - {c.line for c in near} - beams_only, set(self.covered()))

    @staticmethod
    def covered():
        """The lines with no picture of their own: one under the first drop, two under the
        built-in fish, one under the sparkles, one the credit stays up for."""
        return (9, 45, 46, 57, 59)

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE).lower())
        for name, every in self.shows.items():
            self.assertEqual([(c.at, c.label) for c in every], [(c.at, c.label) for c in self.plain], name)

    def test_the_source_does_not_quote_the_page(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        words = lambda text: re.findall(r"[a-z0-9']+", text.lower())                        # noqa: E731
        lines = [words(line) for line in song.LYRICS_FILE.read_text().splitlines()[1:]]
        four = {tuple(line[i:i + 4]) for line in lines for i in range(len(line) - 3)}
        for path in (song.__file__, __file__):
            with open(path) as f:
                mine = words(f.read())
            self.assertFalse([i for i in range(len(mine) - 3) if tuple(mine[i:i + 4]) in four], path)

    def test_own_pictures_are_registered_and_small(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_credits_and_the_dark_at_the_end(self):
        credit = next(i for i, c in enumerate(self.plain) if song.LEAD in c.label)
        self.assertGreater(self.plain[credit + 1].at - self.plain[credit].at, 1.5 * song.BAR)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
