"""Shoulder Lean: the grid, something going over on every held word, the drops, the chant in the haze, and the limits of the projector."""
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion as m
from shows.tracks import shoulder_lean as song
from tests.test_list_opening import late_openings

PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])       # a made-up page of the right length
NONSENSE = ("zkq", "qxz", "vwq", "qzx")
COLOURS = lambda c: {p[2] for p in c.points if p[2]}                                       # noqa: E731


class ShoulderLean(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.plain = song.cues("")

    def looks(self, prefix, first=-1, end=90):
        return [c for c in self.score.cues if (getattr(c, "look", "") or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def at(self, n, beat=0.0):
        return next((c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001), None)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Shoulder Lean (feat. T.I.)", "Young Dro, T.I.", "music/shoulder-lean.mp3"))
        self.assertAlmostEqual(song.DURATION, 258.692, delta=.01)
        for n, t in [(0, 2.402), (8, 27.683), (28, 90.886), (36, 116.167), (52, 166.729), (60, 192.011), (68, 217.292), (76, 242.573)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.01)

    def test_something_goes_over_on_every_held_word(self):
        """The hook's word is held on beat 2 of the even bars and beats 0 and 2 of the odd ones: a new look is whole on each (a fill bar has its own list)."""
        self.assertEqual(len(song.LEANS), 48)
        for n, beat in song.LEANS:
            if n not in song.FILLS:
                cue = self.at(n, beat)
                self.assertIsNotNone(cue, f"bar {n}, beat {beat}")
                self.assertEqual(cue.kind, show.FRAME, cue.label)

    def test_the_tower_leans_further_at_every_hook_and_stands_at_the_end(self):
        self.assertEqual([c.look for c in self.looks("icon:tilt_tower")], ["icon:tilt_tower"] * 4)
        for h, deg in zip(song.HOOKS, (6, 12, 20, 32)):
            self.assertIn(f"{deg} degrees", self.at(h, 2).label)
        self.assertEqual(self.looks("icon:")[-1].look, "icon:shoulder_prop")

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = self.at(n)
            before = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            if n - 1 in song.FILLS:                 # the fill's last step is the dark
                fill = next(c for c in self.score.cues if abs(c.at - song.bar(n - 1)) < .001)
                self.assertEqual((fill.scenes[0].group, fill.scenes[0].picture), m.OFF[:2])
                self.assertGreaterEqual(fill.scenes[0].seconds, .55)
            else:
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - before.at, song.BLACKOUT - .001)

    def test_the_chant_is_led_by_beams(self):
        inside = [c for c in self.score.cues if song.bar(60) - .001 <= c.at < song.bar(68) - .001]
        self.assertGreaterEqual(len(inside), 11)
        self.assertFalse([c.label for c in inside if not (c.look.startswith(("haze:", "list:chant", "fill")))])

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

    def test_three_colours_but_for_the_peak(self):
        for c in self.plain:
            if not song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(COLOURS(c)), 3, c.label)
                elif show.is_program(c) and c.scenes and not (getattr(c, "look", "") or "").startswith("prog:"):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.group != "dots"}), 4, c.label)
        peak = [c for c in self.plain if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001]
        self.assertGreaterEqual(len([c for c in peak if c.kind == show.FRAME and len(COLOURS(c)) >= 4]), 8)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 85)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-0.6 <= late <= (9 if "Haze" in c.label else 5), f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        self.assertEqual({i for i in range(1, len(song.ONSETS))} - {c.line for c in near}, {8, 19, 36, 44, 60, 72})      # fills and built-ins
        for n in (18, 43):
            self.assertEqual(self.at(n).look, song.BUILTINS[n])

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 5)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_word_and_the_title_never_twice_the_same_way(self):
        for prefix, least in (("word:", 7), ("title:", 4)):
            seen = [c.look for c in self.looks(prefix)]
            self.assertEqual(len(seen), len(set(seen)))
            self.assertGreaterEqual(len(seen), least)

    def test_shapes_left_out(self):
        """A star in a ring can pass for a pentagram, and the four-blade pinwheel can be misread."""
        drawn = {(s.group, s.picture) for c in self.score.cues for s in getattr(c, "scenes", None) or []}
        self.assertFalse(drawn & {("arcs", m.STAR_RING), ("lines", m.STAR5), ("lines", m.PINWHEEL)})

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters or figures only bends."""
        lettered = [c for c in self.plain if getattr(c, "text", None)]
        self.assertGreaterEqual(len(lettered), 14)
        for c in lettered:
            self.assertFalse(any((c.cnf or [0] * 13)[6:11]), c.label)

    def test_a_page_changes_nothing_on_the_wall_and_never_reaches_a_label(self):
        same = lambda cues: [(c.at, c.label, c.points) for c in cues]                      # noqa: E731
        for page in (PAGE, "one line\nand another", None):
            self.assertEqual(same(song.cues(page)), same(self.plain))
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE)])
        self.assertEqual(song.slots(PAGE)[1], [])
        self.assertTrue(song.slots("one line\nand another")[1])

    def test_source_does_not_quote_the_page(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        self.assertEqual(song.slots()[1], [])
        words = lambda text: "".join(ch if ch.isalnum() else " " for ch in text.lower()).split()       # noqa: E731
        page = " " + " ".join(words(song.LYRICS_FILE.read_text().split("\n", 1)[1])) + " "          # without its header, which is the title
        source = words(Path(song.__file__).read_text())
        found = [i for i in range(len(source) - 3) if f" {' '.join(source[i:i + 4])} " in page]
        self.assertFalse(found, f"{len(found)} runs of four words from the page stand in the module")

    def test_own_pictures_are_small_enough_for_the_library(self):
        for name, (_, steps, *_rest) in song.MINE.items():
            for k in range(steps):
                self.assertLessEqual(icons.cost(name, k), 70, f"{name} {k}")

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.LEAD, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
