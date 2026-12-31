"""Gyalchester: the grid, the drops, pictures on the snares and beams on the 808, the arms that grow, the one rainbow, the projector's limits."""
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import motion
from shows.tracks import gyalchester as song
from tests.test_list_opening import late_openings

PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])      # a made-up page of the right length
NONSENSE = ("zkq", "qxz", "qzx", "vwq")


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Gyalchester(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain, "made-up page": song.cues(PAGE)}
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if (getattr(c, "look", "") or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Gyalchester", "Drake", "music/gyalchester.mp3"))
        self.assertAlmostEqual(song.DURATION, 189.23, delta=.01)
        for n, t in [(0, .010), (4, 14.667), (13, 47.644), (16, 58.636), (21, 76.957), (37, 135.583), (41, 150.239), (46, 168.560), (51, 186.880)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                before = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                if n == 4:                           # the four shouts run right up to it: their own list goes dark after each
                    self.assertAlmostEqual(before.at, song.bar(3, 2), delta=.001)
                    self.assertEqual(before.program_scenes[0].group, "dots")
                else:
                    self.assertEqual(before.kind, show.BLACKOUT)
                    self.assertGreaterEqual(hit.at - before.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])
        self.assertEqual(song.score(PAGE).missed, [])

    def test_projector_limits(self):
        for name, every in self.shows.items():
            for b in every[1:]:
                self.assertGreaterEqual(b.slack, .1 - 1e-6, f"{name}: {song.where(b.at)} {b.label}")
            for c in every:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
            for label, late in late_openings(every):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 70)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        self.assertFalse([c.label for c in self.plain if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")])

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        lettered = [c for c in self.plain if getattr(c, "text", None)]
        self.assertGreaterEqual(len(lettered), 8)
        for cue in lettered:
            self.assertFalse(any(cue.cnf[6:11]), cue.label)

    def test_hook_pictures_on_the_snares_and_beams_on_the_low_end(self):
        """In the three hooks a picture is whole just ahead of beats 1 and 3; the beams between land on 0 and 2, where the 808 is."""
        for n in (4, 5, 6, 21, 22, 37, 38):
            here = [c for c in self.score.cues if song.bar(n) - .001 <= c.at < song.bar(n + 1) - .001]
            at = [(round((c.at - song.bar(n)) / song.BEAT, 2), getattr(c, "look", "").split(":")[0]) for c in here]
            self.assertEqual([b for b, look in at if look == "picture"], [song.ONE, song.THREE], f"bar {n}")
            for beat, look in at:
                if look == "list":
                    self.assertIn(beat, (0, 2), f"bar {n}")
            self.assertEqual(len(at), 4, f"bar {n}: something new every beat")

    def test_the_lists_step_on_the_drums(self):
        for beat, beats in ((0, 1), (2, 1), (0, 1.45)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), beat, beats)
            t = 0.0
            for s in scenes[1:] + scenes[:1]:
                on = beat + t / song.BEAT
                self.assertLess(min(abs(on - h) for h in (*song.KICKS, *song.SNARES, *song.HATS)), .08)
                self.assertEqual(s.channels["color"] == song.W, min(abs(on - h) for h in song.SNARES) < .08)
                t += s.seconds
            self.assertAlmostEqual(t, beats * song.BEAT, delta=.06)

    def test_three_colours_but_for_the_peak(self):
        for c in self.plain:
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif show.is_program(c) and getattr(c, "scenes", None):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 6)

    def test_the_arms_grow_with_the_hook(self):
        arms = self.looks("arms:")
        self.assertEqual([c.look for c in arms], ["arms:0", "arms:1", "arms:2"])
        self.assertEqual([int((c.at - song.BAR0) / song.BAR) for c in arms], [7, 23, 39])
        up = [c for c in self.score.cues if re.match(r"Up again|The biggest", c.label)]
        size = [max(p[1] for p in c.points[:14]) - min(p[1] for p in c.points[:14]) for c in up]
        self.assertEqual(len(up), 3)
        self.assertEqual(size, sorted(size))
        self.assertGreater(size[2], 1.3 * size[0])

    def test_the_end_is_led_by_beams(self):
        """Bars 44-50 and the first three bars: haze, but for the lead, the name and the credit."""
        for first, end in ((0, 4), (44, 51)):
            self.assertLessEqual(len(self.looks("picture", first, end)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 44, 51)), 6)
        self.assertGreaterEqual(len(self.looks("haze:", 0, 4)), 5)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 4), f"the drop at bar {n} has its haze sweep")

    def test_the_name_never_looks_the_same_twice(self):
        names = self.looks("name:")
        self.assertEqual(len(names), 5)
        self.assertEqual(len({c.look for c in names}), 5)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 55)
        self.assertGreaterEqual(len({c.line for c in near}), len(song.ONSETS) - 3)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-.6 <= late <= 2.2, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_shapes_left_out(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), (("arcs", motion.STAR_RING), ("lines", motion.PINWHEEL)), c.label)

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_the_page_changes_nothing(self):
        for page in (PAGE, "one line\nand another"):
            self.assertEqual([(c.at, c.label) for c in song.cues(page)], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        said = [getattr(c, "text", None) for c in self.plain if c.at > song.bar(song.CALM)]
        self.assertIn("DRAKE", said)
        self.assertIn("GYALCHESTER", said)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
