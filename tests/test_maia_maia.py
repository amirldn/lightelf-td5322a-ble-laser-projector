"""Maia Maia: the grid, the drops, the break drawn on its own snares, the chant's phrases, the growing ring, the title, and the limits of the projector."""
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion as m
from shows.tracks import maia_maia as song
from tests.test_list_opening import late_openings

COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731
CRACKS = {m.STAR12, m.STAR8, m.WEDGES}                                                     # what the wood splits into
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * 12])


def step_times(cue):
    """(seconds after the cue, scene) for one turn of a list: it opens on its second scene and plays the first last."""
    t, out = 0.0, []
    for scene in cue.scenes[1:] + cue.scenes[:1]:
        out.append((t, scene))
        t += scene.seconds
    return out


class MaiaMaia(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")

    def looks(self, prefix, first=0, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Maia Maia", "Nia Archives, CLIPZ", "music/maia-maia.mp3"))
        self.assertAlmostEqual(song.DURATION, 181.499, delta=.01)
        for n, t in [(0, .137), (16, 22.725), (32, 45.313), (64, 90.490), (80, 113.078), (112, 158.255)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertLess(song.bar(song.END), song.DURATION)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = next(c for c in self.plain if abs(c.at - song.bar(n)) < .001)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_the_wood_splits_on_the_snares_of_each_break(self):
        """`rings`, `split` and the drops flash a star on exactly the beats where that part's break has its snares."""
        checked = 0
        for cue in self.score.cues:
            look = getattr(cue, "look", "")
            if look not in ("list:rings", "list:split", "drop"):
                continue
            n = int((cue.at - song.BAR0) / song.BAR + 1e-6)
            two = 48 <= n < 64 or 96 <= n < 112
            snares = song.SNARES[two]
            hits = [cue.at + t for t, s in step_times(cue) if s.group == "lines" and s.picture in CRACKS]
            for snare in snares:
                near = min(abs(((h - song.BAR0) / song.BEAT - snare + 2) % 4 - 2) for h in hits)
                self.assertLess(near * song.BEAT, .06, f"{song.where(cue.at)} {cue.label}: beat {snare}")
            checked += 1
        self.assertGreaterEqual(checked, 18)

    def test_a_picture_or_a_list_lands_on_every_phrase_of_the_chant(self):
        """Within a beat of the bar line each phrase starts on; the two under the riser belong to the riser."""
        self.assertEqual(len(song.PHRASES), 32)
        for n in song.PHRASES:
            near = min(abs(c.at - song.bar(n)) for c in self.plain if c.kind != show.BLACKOUT)
            self.assertLess(near, 1.01 * song.BEAT, f"bar {n}")
        pictures = [n for n in song.PHRASES if any(c.kind == show.FRAME and abs(c.at - song.bar(n)) < 1.01 * song.BEAT for c in self.plain)]
        self.assertGreaterEqual(len(pictures), 25)

    def test_the_ring_grows_until_the_peak_and_ends_as_it_began(self):
        rings = [c for c in self.score.cues if getattr(c, "look", "") == "icon:tree_ring"]
        strokes = [len({i for i, p in enumerate(c.points) if p[2] == 0}) for c in rings]
        first = [n for n, c in enumerate(rings) if "MOTIF" in c.label]
        self.assertEqual([c.label.split(": ")[1].split()[0] for c in (rings[i] for i in first)], ["one", "two", "three", "four", "five", "five", "one"])
        self.assertEqual(strokes[0], strokes[-1])
        self.assertEqual([len(icons.icon("tree_ring", k)) for k in range(5)], sorted(len(icons.icon("tree_ring", k)) for k in range(5)))

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_the_page_changes_nothing_and_none_of_it_is_printed(self):
        same = [(c.at, c.label, c.commands) for c in self.plain]
        for page in (None, PAGE, "one line"):
            self.assertEqual([(c.at, c.label, c.commands) for c in song.cues(page)], same)
        self.assertEqual({c.text for c in self.score.cues if getattr(c, "text", None)}, {song.WORD, *song.CREDITS})

    def test_no_label_quotes_the_page(self):
        words = song.lyrics_source().lower().split()
        runs = {" ".join(words[i:i + 4]) for i in range(len(words) - 3)}
        for c in self.plain:
            said = c.label.lower().replace(",", "").replace(":", "").split()
            self.assertFalse(runs & {" ".join(said[i:i + 4]) for i in range(len(said) - 3)}, "a label quotes the page")

    def test_projector_limits(self):
        for a, b in zip(self.plain, self.plain[1:]):
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.plain:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.plain):
            self.assertLess(late, .55, label)

    def test_no_size_pulse_on_a_short_lived_frame(self):
        for a, b in zip(self.plain, self.plain[1:]):
            if a.kind == show.FRAME and a.cnf and a.cnf[5]:
                self.assertGreaterEqual(b.at - a.at, 1.5 * song.BAR, a.label)

    def test_three_colours_until_the_peak(self):
        for c in self.plain:
            before = c.at < song.bar(song.PEAK) - .001
            if before and c.kind == show.FRAME:
                self.assertLessEqual(len(COLOURS(c)), 3, c.label)
            elif before and show.is_program(c) and getattr(c, "scenes", None) and not c.label.startswith("prog:"):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.group != "dots"} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(112) and c.kind == show.FRAME and len(COLOURS(c)) >= 5])
        self.assertFalse([c for c in self.plain if c.at >= song.bar(112) - .001 and c.kind == show.FRAME and len(COLOURS(c)) > 3])

    def test_the_first_ten_bars_are_beams(self):
        self.assertFalse(self.looks("icon:", 0, 10) + self.looks("title", 0, 10) + self.looks("logo", 0, 10))
        self.assertGreaterEqual(len(self.looks("haze:", 0, 10)), 5)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_title_never_looks_the_same_twice(self):
        titles = [c for c in self.plain if "THE TITLE" in c.label]
        self.assertEqual(len(titles), 8)
        self.assertEqual(len({c.label for c in titles}), 8)
        self.assertEqual(len({tuple(map(tuple, c.points)) for c in titles}), 8)

    def test_no_picture_scrolls(self):
        """A drawing that scrolls (cnf 9 and 10) tears where it wraps at the window's edge."""
        for cue in self.plain:
            if cue.kind == show.FRAME and cue.cnf and not cue.look.startswith("haze:"):
                self.assertFalse(any(cue.cnf[9:11]), cue.label)

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for cue in self.plain:
            if getattr(cue, "text", None):
                self.assertFalse(any(cue.cnf[6:11]), cue.label)

    def test_credits_up_two_bars_and_the_dark_at_the_end(self):
        for name in song.CREDITS:
            i = next(i for i, c in enumerate(self.plain) if getattr(c, "text", None) == name)
            self.assertGreaterEqual(self.plain[i + 1].at - self.plain[i].at, 2 * song.BAR - .01)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
