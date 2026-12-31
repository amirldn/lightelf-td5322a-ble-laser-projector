"""Hands on the Wheel: the grid, the sung title, the drops, the drum loop the lists play, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import hands_on_the_wheel as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class HandsOnTheWheel(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Hands on the Wheel (feat. Asap Rocky)", "ScHoolboy Q, A$AP Rocky", "music/hands-on-the-wheel.mp3"))
        self.assertAlmostEqual(song.DURATION, 197.132, delta=.01)
        for n, t in [(0, .022), (4, 15.022), (8, 30.022), (24, 90.022), (32, 120.022), (48, 180.022), (52, 195.022)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        """Out of a hole a blackout comes first; out of a drum fill the fill itself ends dark, for as long as its last step says."""
        self.assertEqual(sorted(song.DROPS), sorted([*song.HOLES, *song.FILLS]))
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                before = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                if n in song.HOLES:
                    self.assertEqual(before.kind, show.BLACKOUT)
                    self.assertGreaterEqual(hit.at - before.at, song.BLACKOUT - .001)
                else:
                    last = before.scenes[0]                                        # the kit sends the step that plays last first
                    self.assertEqual(last.picture, motion.OFF[1])
                    self.assertGreaterEqual(last.seconds, .4)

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

    def test_the_lists_play_the_drum_loop(self):
        """Every step starts on a measured hit, and the clap look is up on the claps only."""
        for start, beats in ((0, 2), (2, 2), (3.6, 2)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), start, beats)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, beats * song.BEAT, delta=.06)
            near = lambda beat, hits: min(abs((beat + start) % 4 - h) for h in hits) < .08                    # noqa: E731
            for beat, color in starts[1:]:
                self.assertTrue(near(beat, (*song.KICKS, *song.CLAPS)))
                self.assertEqual(color == song.W, near(beat, song.CLAPS))

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 4)

    def test_the_fog_is_all_beams(self):
        """Bars 0-3 are light in the air but for one clock; in the last title section beams stand where the lists were."""
        self.assertGreaterEqual(len(self.looks("haze:", 0, 4)), 7)
        self.assertEqual(len(self.looks("icon:", 0, 4)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 35, 40)), 4)
        self.assertFalse(self.looks("list:", 36, 40))

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_a_builtin_has_a_second_before_the_next_frame(self):
        for name, every in self.shows.items():
            for a, b in zip(every, every[1:]):
                if a.label.startswith("prog:"):
                    self.assertGreaterEqual(b.slack, 1, f"{name}: {b.label}")

    def test_the_title_lands_on_its_last_word(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 12)
        self.assertEqual(len({c.look for c in titles}), 12, "never printed the same way twice")
        for c in titles:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertTrue(1.1 <= beat <= 1.55, f"{c.label}: beat {beat:.2f}")

    def test_the_hands_come_off_on_the_shout(self):
        """In the title sections something lets go of the helm on every shouted answer."""
        for n in (4, 5, 6, 20, 21, 22, 36, 37, 38):
            self.assertTrue([c for c in self.looks("icon:", n, n + 1) if abs(c.at - song.bar(n, song.ANSWER)) < .1], f"bar {n}")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if cue.cnf and (getattr(cue, "text", None) or "TITLE" in cue.label or "Credit" in cue.label or "apital Q" in cue.label or "compass" in cue.label):
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        name = tuple(words(song.TITLE)[:4])                                             # the title is a line of the song
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)} - {name}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual([i for i in range(len(code)) if tuple(code[i:i + 4]) in runs], [], path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.MAKER, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
