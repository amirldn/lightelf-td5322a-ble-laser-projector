"""21 Questions: the grid, the count to twenty-one, the drops, the drum loop the lists play, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import fifty_21_questions as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class TwentyOneQuestions(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("21 Questions", "50 Cent, Nate Dogg", "music/fifty-21-questions.mp3"))
        self.assertAlmostEqual(song.DURATION, 224.44, delta=.01)
        for n, t in [(0, 1.829), (12, 32.781), (20, 53.415), (44, 115.319), (60, 156.588), (76, 197.858), (85, 221.072)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.01)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_a_lamp_for_every_tap_of_the_count_in(self):
        taps = self.looks("taps")[0]
        t, starts = taps.at, []
        for s in taps.scenes[1:] + taps.scenes[:1]:
            if s.group != "dots":
                starts.append(t)
            t += s.seconds
        self.assertEqual(len(starts), len(song.TAPS))
        for lit, tap in zip(starts, song.TAPS):
            self.assertAlmostEqual(lit, tap, delta=.06)
        self.assertGreater(t, song.bar(0), "the list must not start over before the first hit")
        self.assertLess(t, song.bar(0) + .15)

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
        self.assertGreater(len(seen), 90)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_loop(self):
        """Every step starts on a measured hit, and the clap look is up on beats 1 and 3 and nowhere else."""
        for beat, beats in ((0, 4), (2, 2), (1, 3)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.B), lambda i: motion.spec(motion.STAR8, color=song.W), beat, beats)
            t, claps = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                at = (t / song.BEAT + beat) % 4
                self.assertLess(min(abs(at - h) for h in (*song.HITS, 4)), .1)
                if s.channels["color"] == song.W:
                    claps.append(round(at))
                t += s.seconds
            self.assertAlmostEqual(t, beats * song.BEAT, delta=.06)
            self.assertEqual(claps, [c for c in song.CLAPS if beat <= c < beat + beats])

    def test_the_lightbox_counts_to_twenty_one(self):
        boxes = self.looks("box:")
        self.assertEqual([c.text for c in boxes], [str(q) for q in range(1, 22)])
        self.assertEqual(len(song.ASKED), 21)
        self.assertGreaterEqual(len(set(song.BOXES)), 14)
        for q, c in enumerate(boxes):
            self.assertNotEqual(song.BOXES[q], song.BOXES[q - 1])
            n, beat = song.ONSETS[song.ASKED[q]]
            late = (c.at - song.bar(n, beat)) / song.BEAT                     # lit as the question ends (the bridge asks two in a line)
            self.assertTrue(2 <= late <= 8.1, f"question {q + 1}: {late:.1f} beats after its line starts")
        self.assertAlmostEqual(boxes[-1].at, song.bar(73, song.SUNG), delta=.001, msg="the last number is lit on its own word")

    def test_the_two_come_together(self):
        steps = [c.label for c in self.looks("icon:quiz_couple")]
        self.assertGreaterEqual(len(steps), 6)
        apart = lambda k: min(abs(p[0]) for role, s in song._couple(k) if role < 2 for p in s)       # noqa: E731
        self.assertGreater(apart(0), apart(1))
        self.assertGreater(apart(1), apart(2))
        self.assertGreater(apart(2), apart(3))
        self.assertTrue(song.PEAK <= (self.looks("icon:quiz_couple")[-1].at - song.BAR0) / song.BAR < song.CALM)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.group != "dots"} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_second_hook_is_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 36, 44) + self.looks("logo:", 36, 44) + self.looks("box:", 36, 44))
        self.assertEqual(len(self.looks("title:", 36, 44)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 36, 44)), 12)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertEqual(len({c.look for c in self.looks("title:")}), len(self.looks("title:")), "never printed the same way twice")
        self.assertGreaterEqual(len(self.looks("title:")), 6)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_shapes_that_can_be_misread_stay_out(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or ():
                self.assertNotIn((s.group, s.picture), {("lines", motion.PINWHEEL), ("arcs", motion.STAR_RING)}, c.label)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 8.1, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters or numbers only bends."""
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
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.MAKER, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
