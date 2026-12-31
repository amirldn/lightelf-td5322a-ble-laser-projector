"""Headsprung: the grid, the sung title, the drops, the drum part the lists play, the pictures on their lines, the words, the limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import headsprung as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Headsprung(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain}
        cls.poses = {k: set() for k in range(10)}               # which pose of Jack's each label stands for
        with patch.object(song.Score, "jack", lambda s, n, beat, k, colors, what, *a, **kw: cls.poses[k].add(f"Jack: {what}")):
            song.score("")
        with patch.object(song, "WORDS", MADE_UP):
            cls.shows["made-up page"] = song.cues(PAGE)
            cls.missed_paged = song.score(PAGE).missed
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Headsprung", "LL COOL J", "music/headsprung.mp3"))
        self.assertAlmostEqual(song.DURATION, 267.32, delta=.01)
        for n, t in [(0, 1.25), (16, 39.689), (48, 116.567), (80, 193.445), (96, 231.884)]:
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
        """Whatever beat a list starts on, its steps start on measured hits, and the snare look is up on beats 1 and 3 and nowhere else."""
        for beat in (0, .75, 1.5, 2.5, 3, 3.5):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), beat, 2)
            t = 0.0
            for i, s in enumerate(scenes[1:] + scenes[:1]):
                at = (beat + t / song.BEAT) % 4
                if i:
                    self.assertLess(min(abs(at - h) for h in (*song.KICKS, *song.SNARES, 4)), .1, f"list from beat {beat}")
                    self.assertEqual(s.channels["color"] == song.W, min(abs(at - h) for h in song.SNARES) < .1)
                t += s.seconds
            self.assertAlmostEqual(t, 2 * song.BEAT, delta=.06)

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

    def test_the_second_hook_2_is_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 56, 64) + self.looks("logo:", 56, 64))
        self.assertEqual(len(self.looks("title:", 56, 64)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 56, 64)), 12)

    def test_neither_of_the_two_shapes_to_avoid(self):
        used = {(s.group, s.picture) for c in self.score.cues for s in getattr(c, "scenes", None) or []}
        self.assertGreater(len(used), 25)
        for shape, group in ((motion.PINWHEEL, "lines"), (motion.STAR_RING, "arcs")):
            avoid = motion.spec(shape, group)
            self.assertNotIn((avoid[0], avoid[1]), used)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_spring_gets_longer(self):
        """One turn in hook 1, two by its end; one to four in the bridge; and the head off the end of it only at the peak."""
        turns = {2: 1, 3: 2, 6: 3, 7: 4, 8: 5}
        up = [(c.at, turns[k]) for c in self.looks("icon:jack_spring") for k in turns if c.label in self.poses[k]]
        self.assertEqual([t for at, t in up if at < song.bar(32)], [1, 2])
        self.assertEqual([t for at, t in up if song.bar(64) < at < song.bar(80)], [1, 2, 3, 3, 4])
        self.assertTrue(all(at >= song.bar(song.PEAK) for at, t in up if t == 5))
        self.assertEqual(len([t for _, t in up if t == 5]), 2)

    def test_the_title_lands_on_the_sung_beat(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 12)
        self.assertEqual(len({c.look for c in titles}), 12, "never printed the same way twice")
        for c in titles[:-1]:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertIn(int(n), song.CHANTS, c.label)
            self.assertAlmostEqual(beat, song.SUNG, delta=.01, msg=c.label)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 4.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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
        self.assertIn(song.ARTIST, labels)
        self.assertIn("THE TITLE", labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
