"""BE YOUR GIRL: the grid, the drops, the swing the lists step on, the bass line, the eight, the ball, the title, the words, the projector's limits."""
import hashlib
import math
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import be_your_girl as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class BeYourGirl(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("BE YOUR GIRL", "Teedra Moses", "music/be-your-girl.mp3"))
        self.assertAlmostEqual(song.DURATION, 268.12, delta=.01)
        for n, t in [(0, .103), (16, 33.494), (32, 66.886), (52, 108.625), (80, 167.059), (96, 200.451), (128, 267.233)]:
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
        self.assertGreater(len(seen), 100)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_step_on_the_drum_part(self):
        """Every step of a list starts on a measured kick, hat, bass note or clap, and the clap has a look of its own."""
        for n in (20, 21):
            on = song.hits(n, 0, 4)
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            self.assertEqual(len(starts), len(on))
            for (beat, color), (true, clap) in zip(starts, on):
                self.assertAlmostEqual(beat, true, delta=.11)
                self.assertEqual((color == song.W), clap)
                self.assertEqual(clap, true in (1, 3))
        self.assertTrue(any(b % .5 for b, _ in song.hits(20, 0, 4)), "the song swings: these are not even eighths")

    def test_the_bass_alone_gets_a_wheel_a_note(self):
        lists = [c for c in self.looks("list:bassline")]
        self.assertGreaterEqual(len(lists), 4)
        self.assertTrue(all(72 <= (c.at - song.BAR0) / song.BAR < 78 for c in lists))
        self.assertEqual(len(song.NOTES), len(song.BASS))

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

    def test_the_breakdown_is_beams_only(self):
        inside = [c for c in self.score.cues if song.bar(64) <= c.at < song.bar(72) - .001]
        self.assertGreaterEqual(len(inside), 14)
        for c in inside:
            self.assertTrue(c.label.startswith("Haze"), c.label)
            self.assertAlmostEqual(((c.at - song.BAR0) / song.BEAT) % 2, 1, delta=.01, msg="on a clap")

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_a_frame_that_turns_stays_on_the_wall_all_the_way_round(self):
        """Rotation swings a corner out past the edge that the frame respects at rest."""
        for c in self.plain:
            if c.points and c.cnf and c.cnf[6]:
                self.assertLessEqual(max(math.hypot(p[0], p[1]) for p in c.points), 345, c.label)

    def test_only_skaters_and_the_ball_turn_and_never_slowly(self):
        """cnf 7 and 8 turn a frame until it is a line. From 205 up that lasts a tenth of a second; a picture to be read bends instead."""
        for c in self.score.cues:
            look = getattr(c, "look", "")
            if not look.startswith("icon:") or look.startswith("icon:rink_ball"):
                continue
            cnf = show.build([c])[0].cnf
            for turn in (cnf[7], cnf[8]):
                if turn:
                    self.assertTrue(look.startswith(("icon:rink_skater", "icon:rink_pair", "icon:rink_train")), c.label)
                    self.assertGreaterEqual(turn, 205, c.label)

    def test_the_eight_closes(self):
        self.assertEqual([c.look for c in self.looks("icon:rink_eight")], [f"icon:rink_eight:{k}" for k in range(4)])

    def test_the_ball_never_turns_the_same_way_twice(self):
        spins = [tuple(show.build([c])[0].cnf) for c in self.looks("icon:rink_ball")]
        self.assertGreaterEqual(len(spins), 6)
        self.assertEqual(len(set(spins)), len(spins))

    def test_he_turns_round_at_the_peak(self):
        turned = self.looks("icon:rink_notice:1")
        self.assertEqual([int((c.at - song.BAR0) // song.BAR) for c in turned], [song.PEAK])

    def test_the_title_is_written_a_new_way_each_time_near_its_line(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 8)
        self.assertEqual(len({c.look for c in titles}), 8)
        for c in titles[:-1]:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(0 <= late <= .6, f"{c.label}: {late:.2f} beats")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 60)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 6, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.SINGER, labels)
        self.assertIn(song.REMIXER, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
