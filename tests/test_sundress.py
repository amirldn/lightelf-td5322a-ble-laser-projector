"""Sundress: the grid, the drops, the drum part the lists play, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import sundress as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Sundress(unittest.TestCase):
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
        return [c for c in self.score.cues if (getattr(c, "look", "") or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def near(self, n, beat):
        return next(c for c in self.score.cues if abs(c.at - song.bar(n, beat)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Sundress", "A$AP Rocky", "music/sundress.mp3"))
        self.assertAlmostEqual(song.DURATION, 158.206, delta=.01)
        for n, t in [(0, .204), (8, 15.564), (28, 53.964), (44, 84.684), (60, 115.404), (76, 146.124)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (8, 28, 44, 60))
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
            for b in every[1:]:
                self.assertGreaterEqual(b.slack, .1, f"{name}: {song.where(b.at)} {b.label}")
            for c in every:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
            for label, late in late_openings(every):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_no_size_pulse(self):
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and c.cnf[5]], name)

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_part(self):
        """Every step starts on a measured hit, and only the kicks get the kick's look: the line, the street, the street's odd bar."""
        for n, kicks in ((9, (0, 1, 2, 3)), (49, (0, 3)), (47, (0, 1.5, 3))):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.W), lambda i: motion.spec(motion.STAR8, color=song.Y), n, 0, 4)
            t = 0.0
            for s in scenes[1:] + scenes[:1]:
                beat = t / song.BEAT
                self.assertLess(min(abs(beat - h) for h in {*kicks, *song.BASS}), .13)
                self.assertEqual(s.channels["color"] == song.W, min(abs(beat - h) for h in kicks) < .13, f"bar {n} beat {beat:.2f}")
                t += s.seconds
            self.assertAlmostEqual(t, song.BAR, delta=.06)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_wind_is_beams_only(self):
        self.assertFalse(self.looks("icon:", 36, 44) + self.looks("logo:", 36, 44) + self.looks("title:", 36, 44))
        self.assertGreaterEqual(len(self.looks("haze:", 36, 44)), 6)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_sunflower_grows(self):
        grown = [next(k for k, end in enumerate(("a shoot", "a bud on it", "half open", "wide open", "wilts under it")) if c.label.endswith(end)) for c in self.looks("icon:growing_sunflower")]
        self.assertEqual(grown, [0, 1, 2, 4, 3])
        self.assertTrue(self.looks("icon:sunflower_field", song.PEAK, song.CALM))

    def test_both_jokes_are_new_every_time_and_on_the_held_words(self):
        hands = [self.near(n + 1, 3.0).look for n in (8, 28, 60)]
        men = [(self.near(n + 5, 3.0).look, self.near(n + 6, 1.1).look) for n in (8, 28, 60)]
        self.assertEqual(len(set(hands)), 3)
        self.assertEqual(len(set(men)), 3)
        self.assertTrue(all(a == b and a.startswith("icon:") for a, b in men))

    def test_the_title_is_never_drawn_the_same_way_twice(self):
        self.assertEqual([c.look for c in self.looks("title:")], ["title:0", "title:1", "title:2", "title:3"])

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 55)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.1 <= late <= 7.2, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        self.assertTrue({*range(28, 44)} <= {c.line for c in near}, "every rapped line has its picture")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 375, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        self.assertTrue([c for c in self.shows["made-up page"] if getattr(c, "text", None) == "QXZ"])
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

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

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        self.assertIn(song.MAKER, " | ".join(c.label for c in self.plain))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
