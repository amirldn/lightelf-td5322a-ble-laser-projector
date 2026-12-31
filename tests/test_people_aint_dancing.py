"""People Ain't Dancing: the grid, the refrain's word, the lamps, the drops, the bass line the lists play, the row by the wall, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import people_aint_dancing as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class PeopleAintDancing(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("People Ain't Dancing (feat. Kah-Lo)", "Billen Ted, Kah-Lo", "music/people-aint-dancing.mp3"))
        self.assertAlmostEqual(song.DURATION, 154.86, delta=.01)
        for n, t in [(0, .225), (8, 15.585), (24, 46.305), (48, 92.385), (64, 123.105), (80, 153.825)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_the_lamp_goes_out_on_its_word(self):
        """Before four of the drops, and at the end, a lamp is up as the long line reaches it and the dark falls on beat 1.5."""
        for n in (23, 31, 47, 79):
            lamp, dark = [c for c in self.score.cues if song.bar(n) - .001 <= c.at < song.bar(n + 1) - .001]
            self.assertEqual(lamp.look, f"icon:{song.PLACES[n][0]}")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(dark.at, song.bar(n, 1.5), delta=.001)

    def test_every_long_line_gets_a_lamp_of_its_own(self):
        lamps = [c for c in self.score.cues if c.label.startswith("The lamp")]
        self.assertEqual([int((c.at - song.BAR0) / song.BAR + .001) for c in lamps], sorted(song.PLACES))
        self.assertEqual(len(song.THE_LONG_ONE), 11)
        self.assertEqual(len(set(song.PLACES.values())), 11)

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

    def test_no_size_pulse_and_only_sheets_of_light_scroll(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append((what, motion_ or {})) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 70)
        self.assertFalse([what for what, mo in seen if mo.get(5)])
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_bass_line(self):
        """In a list from an even or an odd bar every step starts on a measured hit, and the clap's look is up on beats 1 and 3."""
        for n in (24, 25):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.P), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            hits = [h - 4 * (n % 2) for h in (*song.KICKS, *song.STABS, *song.CLAPS)]
            for beat, color in starts:
                self.assertLess(min(abs(beat - h) for h in hits), .11)
                self.assertEqual(color == song.W, min(abs(beat - 1), abs(beat - 3)) < .11)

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

    def test_no_pink_until_the_first_flower_is_out(self):
        first = next(c for c in self.score.cues if c.label.startswith("THE FIRST ONE OUT"))
        for c in self.score.cues:
            if c.at < first.at:
                if c.kind == show.FRAME:
                    self.assertNotIn(art.COLORS["purple"], colours(c), c.label)
                elif getattr(c, "scenes", None):
                    self.assertNotIn(song.P, {s.channels.get("color") for s in c.scenes}, c.label)
        self.assertIn(art.COLORS["purple"], colours(first))

    def test_the_row_empties(self):
        """The same bed each time, with one flower fewer for each hole."""
        size = [len({round(s[0][0]) for role, s in song._row(k) if role == 0}) for k in range(6)]
        self.assertEqual(size, [5, 4, 3, 2, 1, 0])
        self.assertEqual(len(self.looks("icon:wallflower_row")), 5)

    def test_the_break_is_beams_but_for_the_word(self):
        self.assertFalse(self.looks("icon:", 16, 23) + self.looks("logo:", 16, 23))
        self.assertEqual(len(self.looks("word:", 16, 23)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 16, 23)), 7)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_word_lands_on_the_sung_beat(self):
        words = self.looks("word:")
        self.assertEqual(len(words), 8)
        self.assertEqual(len({c.look for c in words}), 8, "never printed the same way twice")
        for c in words:
            if c.line is not None:
                n, beat = song.ONSETS[c.line]
                self.assertEqual(beat, 1.45)
                self.assertAlmostEqual(c.at, song.bar(n, song.SUNG), delta=.001, msg=c.label)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 55)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.5 <= late <= 4.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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

    def test_the_numbers_never_turn_over(self):
        for c in self.looks("icon:step_chart"):
            self.assertFalse(any(c.cnf[6:9]), c.label)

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
        self.assertIn(song.MAKER, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(len(self.looks("title:")), 2)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
