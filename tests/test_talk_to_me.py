"""Talk To Me: the grid, the title in the dark before each drop, the riff the lists play, the string, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import talk_to_me as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class TalkToMe(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Talk To Me", "Champion, Four Tet, Skrillex, Naisha", "music/talk-to-me.mp3"))
        self.assertAlmostEqual(song.DURATION, 233.0, delta=.05)
        for n, t in [(0, .470), (12, 23.147), (44, 83.620), (60, 113.856), (80, 151.651), (106, 200.785), (120, 227.242)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_dark_then_the_title_then_a_list_on_the_bar_line(self):
        for name, every in self.shows.items():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                title = every[every.index(hit) - 1]
                self.assertEqual(getattr(title, "text", None), song.TALK, f"{name}: bar {n}")
                self.assertAlmostEqual(title.at, song.bar(n - 1, song.SAID), delta=.001)
                before = every[every.index(hit) - 2]
                if before.kind == show.BLACKOUT:
                    dark = before.at
                else:                                                       # a riser that ends on a dark step, long enough to last
                    scenes = before.scenes[1:] + before.scenes[:1]
                    self.assertEqual((scenes[-1].group, scenes[-1].picture), motion.OFF[:2], before.label)
                    dark = before.at + sum(s.seconds for s in scenes[:-1])
                    self.assertGreater(dark + scenes[-1].seconds, title.at, "the list must not come round again")
                self.assertGreaterEqual(title.at - dark, song.HUSH - .001, f"{name}: bar {n}")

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

    def test_the_lists_play_the_riff(self):
        """The kick on every beat in white, the bass stutter between in red: .5, 2.5, 3.75 in even bars, and 1.5 too in odd ones."""
        for n, bass in ((24, (.5, 2.5, 3.75)), (25, (.5, 1.5, 2.5, 3.75))):
            scenes = song.groove(lambda i: motion.spec(motion.STAR8, color=song.W), lambda i: motion.spec(motion.RING, color=song.R), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            self.assertEqual(len(starts), 4 + len(bass))
            for beat, color in starts:
                self.assertLess(min(abs(beat - h) for h in ((0, 1, 2, 3) if color == song.W else bass)), .12)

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

    def test_the_call_is_haze_only(self):
        self.assertFalse(self.looks("icon:", 28, 35.5) + self.looks("logo:", 28, 35.5) + self.looks("title:", 28, 35.5))
        self.assertGreaterEqual(len(self.looks("haze:", 28, 36)), 12)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_string_grows_into_a_web(self):
        threads = [len(c.points) // 2 for c in self.looks("haze:threads", 68, 80)]
        self.assertEqual(threads, sorted(set(threads)))
        self.assertGreaterEqual(threads[-1], 9)
        told = [c.look for c in self.score.cues if getattr(c, "look", "") in ("icon:string_snip", "icon:string_bow_tied", "icon:tin_hello", "icon:tin_party_line", "icon:string_heart_line")]
        self.assertEqual(list(dict.fromkeys(told)), ["icon:string_snip", "icon:string_bow_tied", "icon:tin_hello", "icon:tin_party_line", "icon:string_heart_line"])

    def test_the_title_lands_on_the_sung_beat(self):
        titles = self.looks("title:")
        self.assertEqual(len({c.look for c in titles}), len(titles), "never printed the same way twice")
        self.assertEqual([round((c.at - song.BAR0) / song.BAR - song.SAID / 4, 3) for c in titles], list(song.SAYS))

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 50)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 8, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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
        for name in song.CREDITS:
            self.assertIn(name, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
