"""Buster Cannon: the grid, the shot on the sung beat, the drops, the drum part the lists play, the pictures on their lines, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import motion
from shows.tracks import buster_cannon as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
HOOKS = (16, 24, 56, 64, 96, 104, 112, 120)


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class BusterCannon(unittest.TestCase):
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

    def looks(self, prefix, first=-1, end=song.END + 1):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Buster Cannon", "AJ Tracey", "music/buster-cannon.mp3"))
        self.assertAlmostEqual(song.DURATION, 224.0, delta=.01)
        for n, t in [(0, .036), (16, 27.465), (72, 123.465), (112, 192.036), (122, 209.179), (128, 219.465)]:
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
        self.assertGreater(len(seen), 80)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_shapes_that_can_be_misread_are_not_used(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), {("arcs", motion.STAR_RING), ("lines", motion.PINWHEEL)}, c.label)

    def test_the_shot_lands_on_the_sung_beat(self):
        """The title line ends on beat 3.1 in bars 3, 4, 5 and 7 of either take: every blast is there, and never the same twice running."""
        blasts = self.looks("blast:")
        self.assertGreaterEqual(len(blasts), 13)
        for c in blasts:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertAlmostEqual(beat, song.ROOM, delta=.01, msg=c.label)
            self.assertTrue(any(n - h in (3, 4, 5, 7) for h in HOOKS), f"bar {n}: {c.label}")
        self.assertGreaterEqual(len({c.look for c in blasts}), 7)
        self.assertFalse([a.label for a, b in zip(blasts, blasts[1:]) if a.look == b.look])

    def test_the_lists_play_the_drum_part(self):
        """Bar 36 from its start: every step starts on a measured hit, and the snare's look is up on beat 1."""
        scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), 36, 0, 4)
        t, starts = 0.0, []
        for s in scenes[1:] + scenes[:1]:
            starts.append((t / song.BEAT, s.channels["color"]))
            t += s.seconds
        self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
        for beat, color in starts:
            near = min(song.HITS, key=lambda h: abs(beat - h))
            self.assertLess(abs(beat - near), .13)
            self.assertEqual(color == song.W, near in song.SNARES)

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

    def test_green_is_one_room(self):
        """Green shows on two lines at the top of verse 2, and otherwise only in the rainbow."""
        green = art.COLORS["green"]
        at = [(c.at - song.BAR0) / song.BAR for c in self.plain if c.kind == show.FRAME and green in colours(c)]
        self.assertTrue(all(72 <= n < 74 or song.PEAK <= n < song.CALM for n in at), at)

    def test_two_sections_are_led_by_beams(self):
        for first, end, names in ((0, 8, 0), (96, 104, 2)):
            self.assertFalse(self.looks("act:", first, end) + self.looks("logo:", first, end))
            self.assertEqual(len(self.looks("name:", first, end)), names)
            self.assertGreaterEqual(len([c for c in self.score.cues if c.label.startswith("Haze") and song.bar(first) - .001 <= c.at < song.bar(end) - .001]), 7)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_name_is_hung_up_another_way_each_time(self):
        names = self.looks("name:")
        self.assertEqual(len(names), 8)
        self.assertEqual(len({c.look for c in names}), 8)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.2 <= late <= 5.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_every_line_of_the_verses_has_its_picture(self):
        drawn = {getattr(c, "line", None) for c in self.looks("act:") + self.looks("haze:")}
        self.assertEqual({*range(16, 40), *range(56, 80)} - drawn, set())

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")
                    self.assertLessEqual(max(cue.cnf[11:13]), 130, f"{name}: {cue.label}")

    def test_the_words_from_the_page_are_whole(self):
        """Where a word stands under its picture there is room for every point of both, or the letters would go first."""
        whole = []
        real = song.Score.pic

        def pic(self_, n, beat, what, points, *a, **k):
            if what.endswith("and its word"):
                whole.append((what, len(points), self_.room(song.bar(n, beat))))
            return real(self_, n, beat, what, points, *a, **k)
        with patch.object(song, "WORDS", MADE_UP), patch.object(song.Score, "pic", pic):
            song.score(PAGE)
        self.assertEqual(len(whole), len(song.WORDS))
        for what, points, room in whole:
            self.assertLessEqual(points, 1.05 * room, what)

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
        self.assertEqual([c.text for c in credits], [song.MAKER] * 2)
        for c in credits:
            after = next(x for x in self.score.cues if x.at > c.at)
            self.assertGreater(after.at - c.at, 2, "long enough to read")
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
