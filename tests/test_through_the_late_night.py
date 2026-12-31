"""through the late night: the grid, the drops, the drum part the lists play, the window, the title, the pictures on their lines, the words, the limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import through_the_late_night as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
TITLE_RUN = tuple(song.TITLE.split())


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class ThroughTheLateNight(unittest.TestCase):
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

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("through the late night", "Travis Scott", "music/through-the-late-night.mp3"))
        self.assertAlmostEqual(song.DURATION, 286.236, delta=.01)
        for n, t in [(0, 0), (16, 30.236), (72, 136.063), (112, 211.654), (128, 241.890), (151, 285.354)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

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
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 60)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_part(self):
        """An open bar, a busy one and a bar with no drums: every 808 and clap starts a step of its own kind on its beat."""
        look = [lambda i, c=c: motion.spec(motion.RING, color=c) for c in (motion.RED, motion.WHITE, motion.BLUE)]
        for n in (17, 32, 30, 104, 66):
            scenes, t, starts = song.groove(look, n, 0, 4), 0.0, {}
            for s in scenes[1:] + scenes[:1]:
                starts[round(t / song.BEAT * 2) / 2] = s.channels["color"]
                self.assertLess(abs(t / song.BEAT * 2 - round(t / song.BEAT * 2)), .25, "on an eighth")
                t += s.seconds
            self.assertAlmostEqual(t, song.BAR, delta=.06)
            for beat, what in song.drums(n).items():
                self.assertEqual(starts[beat], motion.RED if what == "kick" else motion.WHITE, f"bar {n} beat {beat}")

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

    def test_the_hook_without_drums_is_for_the_haze(self):
        self.assertFalse(self.looks("icon:", 64, 72) + self.looks("logo:", 64, 72))
        self.assertEqual(len(self.looks("title:", 64, 72)), 2)
        self.assertGreaterEqual(len(self.looks("haze:", 64, 72)), 8)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_moon_crosses_the_window(self):
        windows = self.looks("window:")
        self.assertEqual([c.text for c in windows], list(song.HOURS))
        moons = [min(p[0] for p in song.night_window(k) if p[2] == art.COLORS["white"] and p[1] > -80) for k in range(6)]
        self.assertEqual(moons, sorted(moons))
        self.assertIn(art.COLORS["yellow"], colours(windows[-1]), "the last time it is the sun")

    def test_the_sign_lights_and_goes_out_on_the_claps(self):
        signs = self.looks("sign")
        self.assertEqual([c.text for c in signs], ["D", "DI", "DIN", "DINE", "DINER", "OPEN", "DINER", "DIN", "D"])
        for c in signs:
            self.assertAlmostEqual((c.at - song.BAR0) / song.BEAT % 4, song.CLAP, delta=.01)

    def test_the_title_is_printed_as_it_is_sung(self):
        titles = self.looks("title:")
        self.assertGreaterEqual(len(titles), 12)
        self.assertEqual(len({c.look for c in titles}), len(titles), "never printed the same way twice")
        for c in titles[:-1]:                                # sung in the odd bars, from a little before beat 1 to beat 3
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertTrue(n % 2 and .9 <= beat <= 2.5, f"{song.where(c.at)} {c.label}")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 50)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.2 <= late <= 9, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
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
            self.assertEqual([i for i in range(len(code)) if tuple(code[i:i + 4]) in runs - {TITLE_RUN}], [], path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.MAKER, labels)
        self.assertIn("THE TITLE", labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
