"""GUMMY: the grid, the drops out of the holes in the bass, the drum loop the lists play, the dial, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import gummy as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Gummy(unittest.TestCase):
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

    def looks(self, prefix, first=-1, end=87):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def in_peak(self, cue):
        return song.bar(song.PEAK) - .001 <= cue.at < song.bar(song.CALM) - .001

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("GUMMY", "BROCKHAMPTON", "music/gummy.mp3"))
        self.assertAlmostEqual(song.DURATION, 261.0, delta=.01)
        for n, t in [(0, .13), (3, 9.13), (6, 18.13), (30, 90.13), (62, 186.13), (78.375, 235.255)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_hit(self):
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
        self.assertGreater(len(seen), 100)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_loop(self):
        kick, hat, clap = (lambda i, c=c: motion.spec(motion.RING, color=c) for c in (song.R, song.L, song.W))
        for beat, want in ((0, [song.R, song.L, song.W, song.R, song.L, song.R, song.W, song.R]), (1.5, [song.R, song.L, song.R, song.W, song.R, song.R, song.L, song.W])):
            scenes = song.groove(kick, hat, clap, beat, 4)
            scenes = scenes[1:] + scenes[:1]
            self.assertEqual([s.channels["color"] for s in scenes], want)
            t = 0.0
            for i, s in enumerate(scenes):
                self.assertAlmostEqual(t, i * song.BEAT / 2, delta=.051)
                t += s.seconds

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if self.in_peak(c):
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if self.in_peak(c) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_second_hook_is_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 62, 70) + self.looks("logo:", 62, 70) + self.looks("dial:", 62, 70))
        self.assertEqual(len(self.looks("title:", 62, 70)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 62, 70)), 8)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)

    def test_the_dial_clicks_in_the_holes(self):
        """A number at a time, each while the bass is out: the next cue is the dark, and then a drop."""
        dials = self.looks("dial:")
        self.assertEqual([c.text for c in dials], ["0", "31", "12", "26", "31 12 26"])
        cues = sorted(self.score.cues, key=lambda c: c.at)
        for c in dials:
            dark, hit = cues[cues.index(c) + 1:cues.index(c) + 3]
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertEqual(hit.look, "drop")
            self.assertGreater(dark.at - c.at, .7, "long enough to read")

    def test_the_title_is_never_printed_the_same_way_twice(self):
        titles = self.looks("title:")
        self.assertEqual(sorted(c.look for c in titles), [f"title:{k}" for k in range(8)])

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-1.2 <= late <= 5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        rapped = set(range(16)) | set(range(24, 59))
        self.assertLessEqual(rapped - {c.line for c in near}, {47}, "every rapped line has its picture (47 has the A-Knot)")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters or numbers only bends."""
        lettered = ("icon:twenty_cake", "icon:abc_slate", "icon:choc_coin", "title:", "dial:", "credit")
        for name, cues in self.shows.items():
            for cue in cues:
                if cue.cnf and (getattr(cue, "text", None) or getattr(cue, "look", "").startswith(lettered)):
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
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        credits = self.looks("credit")
        self.assertEqual([c.text for c in credits], [song.ARTIST] * 2)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
