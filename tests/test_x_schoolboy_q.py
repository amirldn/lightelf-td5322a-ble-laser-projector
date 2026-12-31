"""X: the grid, the drops, the count of ten, the drum part the lists play, the pictures on their lines, the words, the projector's limits."""
import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import x_schoolboy_q as song
from tests.test_list_opening import late_openings

# A made-up page of the right length.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class X(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain, "made-up page": song.cues(PAGE)}
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("X", "ScHoolboy Q, 2 Chainz, Saudi", "music/x-schoolboy-q.mp3"))
        self.assertAlmostEqual(song.DURATION, 267.427, delta=.01)
        for n, t in [(0, .015), (8, 14.671), (48, 87.954), (88, 161.236), (128, 234.519)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)
        self.assertAlmostEqual(song.bar(120) - song.bar(0), 219.8473, delta=.002)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        for page in ("", PAGE, None):
            self.assertEqual(song.score(page).missed, [])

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
            self.assertFalse([c.label for c in every if c.kind == show.FRAME and c.cnf and c.cnf[5]], name)

    def test_only_sheets_of_light_scroll(self):
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_part(self):
        """Over the four-bar loop every step starts on a measured hit (or beats 1 and 9, between them), and the clap look is up on every clap only."""
        for n in (8, 9, 10, 11, 57):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                if s.group != motion.OFF[0]:
                    starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            hits = [h - 4 * (n % 4) for h in (*song.KICKS, *song.CLAPS, 1, 9)]
            for beat, color in starts[1:]:
                self.assertLess(min(abs(beat - h) for h in hits), .12)
                self.assertEqual(color == song.W, abs(beat - 2) < .12)

    def test_the_wall_goes_black_between_hits(self):
        lists = [c for c in self.looks("list:") if len(c.scenes) > 3]
        self.assertGreater(sum(any(s.group == motion.OFF[0] and s.channels == dict(motion.OFF[2]) for s in c.scenes) for c in lists), len(lists) * .8)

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

    def test_the_third_hook_is_beams_but_for_one_x(self):
        self.assertFalse(self.looks("icon:", 80, 88) + self.looks("logo:", 80, 88))
        self.assertEqual(len(self.looks("title:", 80, 88)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 80, 88)), 6)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)

    def test_the_count_climbs_to_ten(self):
        """Every time the number falls in the voice the wall counts one on, and once the I is over there is only the X."""
        counts = [(c.text, c.at) for c in self.looks("count:")]
        self.assertEqual([t for t, _ in counts], ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "IX", "IX"])
        falls = [song.bar(d + a, b) for d in (8, 48, 88) for a, b in song.TEN]
        for text, at in counts:
            self.assertLess(min(at - f for f in falls if at - f > -.001), 2 * song.BEAT, text)
        after = [c for c in self.looks("title:", 90, 96)]
        self.assertGreaterEqual(len(after), 2)

    def test_the_x_is_never_drawn_the_same_way_twice(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 9)
        self.assertEqual(len({c.look for c in titles}), 9)

    def test_the_board_ends_on_the_three_taps(self):
        taps = [c for c in self.looks("board", 141)][:3]
        for c, n in zip(taps, song.TAPS):
            self.assertAlmostEqual(c.at, song.bar(n), delta=.001)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time. The X alone is the one letter that reads the same turned round."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.text != song.TITLE and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")
        spun = [c for c in self.score.cues if getattr(c, "look", "") in ("icon:xxl_shirt", "icon:top_marks", "icon:struck_l_plate", "icon:x_podium") and any(c.cnf[6:9])]
        self.assertFalse(spun)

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

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        for name in (song.MAKER, *song.GUESTS):
            self.assertIn(name, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
