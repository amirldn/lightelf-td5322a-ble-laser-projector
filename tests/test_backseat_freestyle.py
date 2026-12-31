"""Backseat Freestyle: the grid, the drops, the tower on the rhyme, the drum part the lists play, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import motion
from shows.tracks import backseat_freestyle as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


class BackseatFreestyle(unittest.TestCase):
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

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Backseat Freestyle", "Kendrick Lamar", "music/backseat-freestyle.mp3"))
        self.assertAlmostEqual(song.DURATION, 212.664, delta=.01)
        for n, t in [(0, .121), (4, 12.589), (12, 37.524), (28, 87.394), (36, 112.329), (44, 137.264), (56, 174.667)]:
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

    def test_no_shape_that_can_be_misread(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), [("lines", motion.PINWHEEL), ("arcs", motion.STAR_RING)], c.label)

    def test_tall_narrow_things_never_turn_edge_on(self):
        tall = ("bell", "bulb", "coins", "brolly", "window", "cake", "bucket", "tower", "mic")
        turned = [c.label for c in self.score.cues if (getattr(c, "look", "") or "").startswith("pic:") and c.look.split(":")[1] in tall and c.cnf and any(c.cnf[6:9])]
        self.assertFalse(turned)

    def test_the_lists_play_the_drum_part(self):
        """Every step of a list starts on a measured kick or snare, and the white look is up on the snare."""
        for n in (20, 21):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, song.BAR, delta=.06)
            hits = [h - (4 if n % 2 else 0) for h in (*song.KICKS, *song.SNARES)]
            for beat, color in starts:
                self.assertLess(min(abs(beat - h) for h in hits), .08)
                self.assertEqual(color == song.W, min(abs(beat - 1), abs(beat - 3)) < .08)

    def test_three_colours_but_for_the_peak(self):
        lit = lambda c: {p[2] for p in c.points if p[2]}                                  # noqa: E731
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(lit(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(lit(c)) >= 5])

    def test_the_night_drive_is_beams(self):
        self.assertFalse(self.looks("pic:", 0, 8) + self.looks("logo:", 0, 8))
        self.assertGreaterEqual(len(self.looks("haze:", 0, 8)), 7)
        self.assertEqual(len(self.looks("lids", 0, 8)), 3)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_tower_grows_on_the_rhyme(self):
        towers = self.looks("pic:tower")
        self.assertEqual([c.look for c in towers], [f"pic:tower:{k}" for k in range(4)])
        for c, n in zip(towers, (10, 22, 38, 58)):
            self.assertAlmostEqual(c.at, song.bar(n, song.RHYME), delta=.001)
            before = self.score.cues[self.score.cues.index(c) - 1]
            self.assertTrue(before.look.startswith("logo:"), "the A-Knot stands there just before it")

    def test_the_wishes_never_come_back_the_same(self):
        """The hook's first two lines come seven times, the first with another pair of pictures every time."""
        pairs = [tuple(c.look for c in self.looks("pic:", n, n + 1))[-2:] for n in (8, 20, 26, 36, 42, 56, 62)]
        self.assertEqual(len(set(pairs)), 7)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 6.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        self.assertEqual({c.line for c in near}, set(range(len(song.ONSETS))), "every line has something of its own")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if (getattr(cue, "text", None) or cue.label in ("Pulling in", "Top of the podium")) and cue.cnf:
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
        self.assertIn(song.ARTIST.upper(), labels)
        self.assertEqual(len({c.look for c in self.looks("title:")}), 3)
        self.assertGreater(self.looks("title:")[-1].at, song.bar(64))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
