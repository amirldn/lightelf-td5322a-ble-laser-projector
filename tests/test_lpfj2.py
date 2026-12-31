"""LPFJ2: the grid, the drops, the chant's eight hits, the drum part the lists play, the arms, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import lpfj2 as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class Lpfj2(unittest.TestCase):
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

    def looks(self, prefix, first=-1, end=60):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Lord Pretty Flacko Jodye 2 (LPFJ2)", "A$AP Rocky", "music/lpfj2.mp3"))
        self.assertAlmostEqual(song.DURATION, 126.96, delta=.01)
        for n, t in [(0, .241), (4, 9.472), (16, 37.164), (20, 46.395), (38, 87.933), (44, 101.779), (52, 120.241)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)
        self.assertAlmostEqual(song.bar(*song.STOP), 121.16, delta=.01)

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

    def test_no_size_pulse_and_nothing_scrolls_but_sheets_of_light(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append((what, motion_ or {})) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 50)
        self.assertFalse([what for what, mo in seen if mo.get(5)])
        self.assertFalse([what for what, mo in seen if (mo.get(9) or mo.get(10)) and not what.lower().startswith("haze")])
        self.assertFalse([what for what, mo in seen if not mo], "every frame moves")

    def test_the_lists_play_the_drum_part(self):
        """In a bar-long list, from an even bar and from an odd one, every step starts on a measured hit and the snare has its own look."""
        for n in (32, 33):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.V), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            hits = [0, *(h - (4 if n % 2 else 0) for h in (*song.KICKS, *song.SNARES, *song.HATS))]
            for beat, color in starts:
                self.assertLess(min(abs(beat - h) for h in hits), .1)
                self.assertEqual(color == song.W, abs(beat - 2) < .1)

    def test_the_chant_changes_the_wall_on_all_eight_hits_twice(self):
        for first, looks in ((24, ("name:", "arms")), (song.PEAK, ("tail:", "name:", "list:", "logo:"))):
            for n, beat in song.CHANT:
                at = song.bar(first + n, beat)
                hit = [c for c in self.score.cues if abs(c.at - at) < .001]
                if first == song.PEAK and (n, beat) == (0, 1):
                    self.assertFalse(hit, "a beat after the peak's own downbeat there is no time for another")
                    continue
                self.assertEqual(len(hit), 1, song.where(at))
                self.assertTrue(any(name in hit[0].look for name in looks), hit[0].look)

    def test_the_arms_go_up_and_the_tail_opens(self):
        arms = [c for c in self.looks("icon:stencil_arms")]
        self.assertEqual([song.where(c.at)[4:9].strip() for c in arms], ["24.8", "25.8", "26.8", "27.8"])
        self.assertEqual([c.look for c in self.looks("tail:")], ["tail:3", "tail:5", "tail:9"])
        spans = [max(abs(p[0]) for p in c.points if p[2]) for c in self.looks("tail:")]
        self.assertEqual(spans, sorted(spans))

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                    self.assertLessEqual(colours(c), {art.COLORS[x] for x in ("purple", "yellow", "white")}, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 3)

    def test_the_first_eight_bars_are_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 0, 8) + self.looks("logo:", 0, 8))
        self.assertEqual(len(self.looks("title:", 0, 8)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 0, 8)), 3)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_a_built_in_is_followed_by_a_list(self):
        """The projector takes 0.75 s to let go of its own animation for a drawing (or a blackout); a list takes over at once."""
        for i, c in enumerate(self.plain):
            if getattr(c, "look", "").startswith("prog:"):
                self.assertTrue(show.is_program(self.plain[i + 1]), self.plain[i + 1].label)

    def test_the_title_is_new_each_time(self):
        titles = self.looks("title:")
        self.assertEqual([c.look for c in titles], ["title:0", "title:1", "title:2"])
        self.assertEqual(len({c.look for c in self.looks("name:")}), 5)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 45)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            if c.line in (21, 43):                       # the chant: one line, four bars long
                self.assertTrue(0 <= late <= 17, c.label)
            else:
                self.assertTrue(-.6 <= late <= 4, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            seen = [cue for cue in cues if getattr(cue, "text", None) or getattr(cue, "look", "") in ("icon:sleeping_handset", "icon:paper_query")]     # Z Z, and a question mark
            self.assertGreaterEqual(len(seen), 11)
            for cue in seen:
                self.assertFalse(any(cue.cnf[5:11]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        title = words(song.TITLE)
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)} - {tuple(title[i:i + 4]) for i in range(len(title) - 3)}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        texts = [getattr(c, "text", None) for c in self.plain]
        self.assertIn(song.MAKER, texts)
        self.assertIn(" ".join(song.FULL), texts)
        stop = next(c for c in self.plain if abs(c.at - song.bar(*song.STOP)) < .001)
        self.assertEqual(stop.kind, show.BLACKOUT)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
