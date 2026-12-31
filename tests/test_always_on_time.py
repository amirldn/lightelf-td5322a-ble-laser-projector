"""Always On Time: the grid, the title on the downbeat, the drops, the pictures on their lines, and the limits of the projector."""
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import motion as m
from shows.tracks import always_on_time as song
from tests.test_list_opening import late_openings

PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])       # a made-up page of the right length
NONSENSE = ("zkq", "qxz", "vwq", "qzx")
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class AlwaysOnTime(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.plain = song.cues("")

    def looks(self, prefix, first=-1, end=song.END + 1):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Always On Time", "Ja Rule, Ashanti", "music/always-on-time.mp3"))
        self.assertAlmostEqual(song.DURATION, 245.917, delta=.01)
        for n, t in [(0, .376), (4, 10.305), (8, 20.233), (32, 79.805), (44, 109.591), (56, 139.377), (80, 198.949)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.005)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = next(c for c in self.plain if abs(c.at - song.bar(n)) < .001)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_black_while_the_drums_are_out_in_verse_three(self):
        dark = next(c for c in self.plain if c.kind == show.BLACKOUT and song.bar(71) < c.at < song.bar(72))
        self.assertAlmostEqual(self.plain[self.plain.index(dark) + 1].at, song.bar(72, 2), delta=.001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_projector_limits(self):
        for a, b in zip(self.plain, self.plain[1:]):
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.plain:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.plain):
            self.assertLess(late, .55, label)

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion=None, **k: seen.append(motion or {}) or real(at, what, points, motion, **k)):
            song.score()
        self.assertGreater(len(seen), 90)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_three_colours_until_the_peak(self):
        for c in self.plain:
            if c.at < song.bar(song.PEAK) - .001:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif show.is_program(c) and c.scenes and not getattr(c, "look", "").startswith("prog:"):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        peak = [c for c in self.plain if song.bar(80) - .001 <= c.at < song.bar(88) - .001]
        self.assertTrue([c for c in peak if c.kind == show.FRAME and len(COLOURS(c)) >= 5])

    def test_the_title_lands_on_the_downbeat_and_never_twice_the_same_way(self):
        titles = [c for c in self.plain if "THE TITLE" in c.label]
        self.assertEqual(len({c.label for c in titles}), len(titles))
        on_the_bar = {round((c.at - song.BAR0) / song.BAR, 3) for c in titles}
        for n in song.ARRIVALS:
            self.assertIn(n, on_the_bar)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 75)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-1.1 <= late <= 5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_the_express_is_led_by_beams(self):
        drawn = [c for c in self.score.cues if song.bar(44) <= c.at < song.bar(52) and getattr(c, "look", "").startswith(("icon:", "title", "pair"))]
        self.assertLessEqual(len(drawn), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 44, 52)), 7)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 5)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_no_five_pointed_star_in_a_list(self):
        """A star joined to a ring, held still, can pass for a pentagram."""
        drawn = {(s.group, s.picture) for c in self.score.cues for s in getattr(c, "scenes", None) or []}
        self.assertFalse(drawn & {("arcs", m.STAR_RING), ("lines", m.STAR5)})

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        lettered = [c for c in self.plain if getattr(c, "text", None)]
        self.assertGreaterEqual(len(lettered), 15)
        for c in lettered:
            self.assertFalse(any((c.cnf or [0] * 13)[6:9]), c.label)

    def test_a_page_changes_nothing_on_the_wall_and_never_reaches_a_label(self):
        same = lambda cues: [(c.at, c.label, c.points) for c in cues]                      # noqa: E731
        for page in (PAGE, "one line\nand another"):
            self.assertEqual(same(song.cues(page)), same(self.plain))
        self.assertEqual(same(song.cues()), same(self.plain))
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE)])
        self.assertEqual(song.slots(PAGE)[1], [])
        self.assertTrue(song.slots("one line\nand another")[1])

    def test_labels_do_not_quote_the_page(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        words = lambda text: "".join(ch if ch.isalnum() else " " for ch in text.lower()).split()       # noqa: E731
        page = " " + " ".join(words(song.LYRICS_FILE.read_text())) + " "
        source = words(Path(song.__file__).read_text())
        found = {i for i in range(len(source) - 3) if f" {' '.join(source[i:i + 4])} " in page}
        self.assertFalse(found, f"{len(found)} runs of four words from the page stand in the module")

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.LEAD, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
