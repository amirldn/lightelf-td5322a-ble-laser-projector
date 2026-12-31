"""Side Effect: the grid, the sung title, the drops, the drum part the lists play, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import side_effect as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class SideEffect(unittest.TestCase):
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

    def looks(self, prefix, first=0, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Side Effect", "Raghd", "music/side-effect.mp3"))
        self.assertAlmostEqual(song.DURATION, 126.855, delta=.01)
        for n, t in [(0, .010), (8, 12.397), (16, 24.784), (40, 61.945), (48, 74.332), (56, 86.719), (72, 111.494), (81, 125.429)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        """Dark by a blackout cue, or (out of a riser) by the riser's own last step."""
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                before = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                if before.kind == show.BLACKOUT:
                    self.assertGreaterEqual(hit.at - before.at, song.BLACKOUT - .001)
                else:
                    self.assertTrue(before.label.startswith("RISER"), before.label)
                    scenes = before.scenes[1:] + before.scenes[:1]          # as they play
                    self.assertEqual((scenes[-1].group, scenes[-1].picture), motion.OFF[:2])
                    lit = sum(x.seconds for x in scenes[:-1])
                    self.assertGreaterEqual(hit.at - before.at - lit, song.BLACKOUT - .05)
                    self.assertGreater(before.at + lit + scenes[-1].seconds, hit.at + .3, "dark until the drop, with room for a slow clock")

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
        self.assertGreater(len(seen), 50)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum_part(self):
        """From either half of a bar, a clap look is up on beats 1 and 3, and every step starts on a measured hit."""
        for beat, beats in ((0, 4), (2, 3), (0.2, 2.5)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.MG), lambda i: motion.spec(motion.STAR8, color=song.W), beat, beats)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.picture, s.channels.get("vflip")))
                t += s.seconds
            self.assertAlmostEqual(t, beats * song.BEAT, delta=.06)
            for at, picture, small in starts[1:]:
                place = (at + beat) % 4
                self.assertLess(min(abs(place - h) for h in (0, 4, *song.KICKS, *song.CLAPS, *song.HATS)), .14)
                if not small:
                    self.assertEqual(picture == motion.STAR8, min(abs(place - c) for c in song.CLAPS) < .14)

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

    def test_the_opening_is_beams_only(self):
        opening = [c for c in self.score.cues if c.at < song.bar(7.5) and c.kind != show.BLACKOUT]
        self.assertTrue(all(c.look.startswith("haze:") or c.look == "riser" for c in opening), [c.look for c in opening])
        self.assertGreaterEqual(len(opening), 6)

    def test_nothing_stands_in_the_silent_bar(self):
        self.assertFalse([c.label for c in self.plain if song.bar(72, .2) < c.at < song.bar(73) - .001])
        self.assertEqual([c for c in self.plain if c.at < song.bar(72, .2)][-1].kind, show.BLACKOUT)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, set(song.BUILTINS.values()))
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_molecule_grows_and_then_dances(self):
        grown = [c.label for c in self.score.cues if getattr(c, "look", "") == "icon:mood_molecule"]
        self.assertEqual(len(grown), 3)
        self.assertIn("dances", grown[-1])
        self.assertTrue(song.bar(song.PEAK) < next(c.at for c in self.score.cues if c.label == grown[-1]) < song.bar(song.CALM))

    def test_the_title_lands_as_it_is_sung(self):
        """On its first word; two beats after it where a drop has the downbeat. The last one is the credit."""
        titles = self.looks("title:")
        self.assertEqual(len(titles), 8)
        self.assertEqual(len({c.look for c in titles}), 8, "never printed the same way twice")
        for c in titles[:-1]:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertAlmostEqual(beat, 3.1 if n in song.DROPS else song.TITLE_BEAT, delta=.01, msg=c.label)

    def test_a_flash_on_the_claps_in_the_hall(self):
        for clap in song.HALL_CLAPS:
            on_it = [c for c in self.plain if abs(c.at - song.bar(*clap)) < .001]
            inside = clap[0] == 73
            self.assertTrue(on_it or inside, clap)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 40)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.5 <= late <= 7.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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
        self.assertIn(f"Credit: {song.ARTIST.upper()}", labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_no_shape_that_can_be_misread(self):
        for c in self.score.cues:
            for x in getattr(c, "scenes", None) or ():
                self.assertNotIn((x.group, x.picture), (("arcs", motion.STAR_RING), ("lines", motion.PINWHEEL)), c.label)


if __name__ == "__main__":
    unittest.main()
