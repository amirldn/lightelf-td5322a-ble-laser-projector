"""Man Of The Year: the grid, the title and the date stamp on their sung words, the drops, the lists on the loop, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import man_of_the_year as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq nht vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "nht", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"nht").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class ManOfTheYear(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Man Of The Year", "ScHoolboy Q", "music/man-of-the-year.mp3"))
        self.assertAlmostEqual(song.DURATION, 216.594, delta=.01)
        for n, t in [(0, .210), (4, 8.781), (20, 43.067), (40, 85.924), (60, 128.781), (80, 171.639), (100, 214.496)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        """The dark is a list of its own, or the last step of the riser: at least 0.6 s of it, and it lasts to the bar line."""
        every = self.score.cues
        for n in song.DROPS:
            hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
            before = max((c for c in every if c.at < hit.at - .001), key=lambda c: c.at)
            self.assertEqual(hit.look, "drop")
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            last = before.scenes[0]                     # a list opens on its second scene, so its first is its last
            self.assertEqual(last.group, "dots", before.label)
            dark = before.at + sum(s.seconds for s in before.scenes) - last.seconds if len(before.scenes) > 1 else before.at
            self.assertGreaterEqual(hit.at - dark, .6, before.label)
            self.assertGreater(before.at + sum(s.seconds for s in before.scenes), hit.at + .1, before.label)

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

    def test_the_lists_play_the_loop(self):
        """In a list on the bar line a red step starts on the clap (beat 2 of every bar), and every step starts on a measured hit."""
        for n in (12, 13):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.W), lambda i: motion.spec(motion.STAR8, color=song.R), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            hits = [h - 4 * (n % 2) for h in song.LOOP]
            for beat, color in starts:
                self.assertLess(min(abs(beat - h) for h in hits), .1)
                self.assertEqual(color == song.R, abs(beat - 2) < .1)

    def test_a_flash_on_every_stammer(self):
        for n in (3, 31, 71):
            cue = next(c for c in self.score.cues if getattr(c, "look", "") == "riser" and abs(c.at - song.bar(n)) < .001)
            t, lit = 0.0, []
            for s in cue.scenes[1:] + cue.scenes[:1]:
                if s.group != "dots":
                    lit.append(t / song.BEAT)
                t += s.seconds
            for beat in song.STAMMER:
                self.assertLess(min(abs(beat - x) for x in lit), .1)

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

    def test_eight_bars_are_haze_only(self):
        here = [c for c in self.score.cues if song.bar(44) - .001 <= c.at < song.bar(51) - .001]
        self.assertGreaterEqual(len(here), 11)
        self.assertEqual([c.label for c in here if not c.look.startswith("haze:")], [])

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n + .01, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_date_stamp_climbs_on_the_sung_word(self):
        stamps = self.looks("year:")
        self.assertEqual(tuple(c.text for c in stamps), song.YEARS)
        for c, n in zip(stamps, song.TURNS):
            early = n + 4 in song.DROPS                  # the dark before a drop needs the beat the last word is on
            self.assertAlmostEqual(c.at, song.bar(n + 3, 1 if early else 2), delta=.01, msg=c.label)

    def test_the_title_lands_on_its_last_word(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 9)
        self.assertEqual(len({c.look for c in titles}), 9, "never printed the same way twice")
        for c, n in zip(titles, song.TURNS):
            self.assertAlmostEqual(c.at, song.bar(n + 2, 3), delta=.01, msg=c.label)

    def test_the_other_pictures_of_the_chorus_land_on_their_words(self):
        for n in song.TURNS:
            for at in (song.bar(n, 2), song.bar(n + 1, 2)):
                self.assertTrue([c for c in self.looks("icon:") if abs(c.at - at) < .01], song.where(at))
            party = [c for c in self.looks("list:" if n in (40, 80) else "icon:") if abs(c.at - song.bar(n + 2)) < .01]
            self.assertTrue(party, "the third line has its picture, or the beams under the big bass")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 50)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.05 <= late <= 4, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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

    def test_figures_and_letters_in_pictures_never_turn_over(self):
        for c in self.looks("icon:torn_almanac") + self.looks("icon:southward_compass") + self.looks("cover"):
            self.assertFalse(any(c.cnf[6:9]), c.label)

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("nht", song.slot_report(PAGE).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)} - {tuple(words(song.TITLE))}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.MAKER, labels)
        self.assertIn("THE TITLE, between two palms", labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
