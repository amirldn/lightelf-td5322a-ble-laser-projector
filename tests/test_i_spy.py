"""I Spy: the grid, the drops, the drum part the lists play, the hooks' landings, the one scarlet thing, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import i_spy as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["qxz zkq vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (0, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
RED = art.COLORS["red"]


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class ISpy(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("I Spy", "Skepta", "music/i-spy.mp3"))
        self.assertAlmostEqual(song.DURATION, 170.32, delta=.01)
        for n, t in [(0, .010), (7.5, 12.867), (24, 41.153), (48, 82.296), (72, 123.439), (80, 137.153), (95, 162.867)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_beat(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_a_list_lands_where_the_bass_opens(self):
        for n in song.OPENS:
            self.assertEqual(len([c for c in self.looks("list:") if abs(c.at - song.bar(n)) < .001]), 1, n)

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

    def test_the_lists_play_the_drum_part(self):
        """Every step after the first starts on a measured hit, and the snare look is up on every snare."""
        hits = (*song.KICKS, *song.SNARES, *song.HATS)
        for n, beat in ((18, 1.5), (40, 0), (41, .5), (64, 0), (87, 2)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.CY), lambda i: motion.spec(motion.STAR8, color=song.W), n, beat, 2)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT + (n % 2) * 4 + beat, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 2 * song.BEAT, delta=.06)
            for at, color in starts[1:]:
                self.assertLess(min(abs(at - h) for h in hits), .13)
                self.assertEqual(color == song.W, min(abs(at - h) for h in song.SNARES) < .13)

    def test_the_lists_start_on_the_drums(self):
        for c in self.looks("list:", 8, 80):
            beat = ((c.at - song.BAR0) / song.BEAT) % 8
            self.assertLess(min(abs(beat - h) for h in (*song.KICKS, *song.SNARES, *song.HATS, 8)), .02, f"{song.where(c.at)} {c.label}")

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

    def test_something_scarlet_hides_in_every_picture_of_the_verses(self):
        for first, end in ((8, 24), (32, 48), (56, 72)):
            pictures = self.looks("icon:", first, end)
            self.assertGreater(len(pictures), 12)
            for c in pictures:
                if c.look not in ("icon:lifted_dome", "icon:popping_fizz"):
                    self.assertIn(RED, colours(c), c.label)

    def test_the_empty_room_is_beams_only(self):
        cues = [c for c in self.score.cues if song.bar(80) <= c.at < song.bar(88)]
        self.assertGreater(len(cues), 12)
        self.assertFalse([c.label for c in cues if "Haze" not in c.label and "dark" not in c.label])
        for n, beat in ((83, 2.1), (85, 2.1), (86, 2.1), (87, 1)):
            self.assertTrue([c for c in cues if abs(c.at - song.bar(n, beat)) < .001], "a new sheet of light on each stab of the string")

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertEqual({c.look for c in self.looks("list:")} - {"list:lamp_on", "list:rush", "list:stabs"}, {f"list:{n}" for n in song.LISTS}, "every list is used")
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_hooks_land_on_the_voice(self):
        for n in song.HOOKS:
            titles, letters = self.looks("title:", n, n + 8), self.looks("letter:", n, n + 8)
            self.assertEqual((len(titles), len(letters)), (2, 2))
            self.assertAlmostEqual(titles[1].at, song.bar(n + 4, song.SPIED), delta=.001)
            for c, b in zip(letters, (n + 1, n + 5)):
                self.assertAlmostEqual(c.at, song.bar(b, song.LETTER), delta=.1)
        for prefix, count in (("title:", 7), ("letter:", 6)):
            every = self.looks(prefix)
            self.assertEqual((len(every), len({c.look for c in every})), (count, count), "never seen the same way twice")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 9, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        self.assertEqual(set(range(len(song.ONSETS))) - {c.line for c in near} - {60}, set(), "every line but the credit's has something of its own")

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

    def test_the_word_is_the_only_thing_the_page_changes(self):
        self.assertEqual([c.at for c in self.shows["made-up page"]], [c.at for c in self.plain])
        self.assertEqual(sum(c.text == "QXZ" for c in self.shows["made-up page"] if hasattr(c, "text")), len(song.WORDS))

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

    def test_shapes_left_out(self):
        with open(song.__file__) as f:
            code = f.read()
        for shape in ("STAR_RING", "PINWHEEL"):
            self.assertNotIn(shape, code)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credit_title_and_the_dark_at_the_end(self):
        self.assertTrue([c for c in self.plain if c.label.startswith("Credit") and c.text == song.MAKER])
        self.assertTrue(self.looks("title:", 88))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
