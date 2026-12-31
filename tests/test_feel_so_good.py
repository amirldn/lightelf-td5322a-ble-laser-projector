"""Feel So Good: the grid, the four sung hits, the held title, the drops, the drum part, the pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import feel_so_good as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class FeelSoGood(unittest.TestCase):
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
        return [c for c in self.score.cues if (getattr(c, "look", "") or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Feel So Good", "Mase", "music/feel-so-good.mp3"))
        self.assertAlmostEqual(song.DURATION, 204.867, delta=.01)
        for n, t in [(0, .643), (4, 9.776), (24, 55.443), (48, 110.242), (72, 165.042), (80, 183.308), (88, 201.575)]:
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
            for a, b in zip(every, every[1:]):
                self.assertGreaterEqual(b.slack, .1, f"{name}: {song.where(b.at)} {b.label}")
                if b.kind == show.FRAME:
                    self.assertGreaterEqual(b.at - a.at, .48, b.label)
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

    def test_two_shapes_are_never_used(self):
        """The projector's four-blade wheel and its star in a ring can be misread."""
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), {("lines", motion.PINWHEEL), ("arcs", motion.STAR_RING)}, c.label)

    def test_the_lists_play_the_drum_part(self):
        """In a list from any bar of the loop the white clap look is up on beat 1, and every step starts on a measured hit."""
        for n in (24, 25, 26, 27):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.V), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            hits = [h - 4 * (n % song.LOOP) for h in (*song.KICKS, *song.CLAPS)]
            for beat, color in starts:
                self.assertTrue(beat < .01 or min(abs(beat - h) for h in hits) < .1, (n, beat))
                self.assertEqual(color == song.W, min(abs(beat - 1), abs(beat - 3)) < .1)

    def test_four_lamps_on_the_four_sung_hits_eight_ways(self):
        lamps = self.looks("four:")
        self.assertEqual([round((c.at - song.BAR0) / song.BAR, 3) for c in lamps], [n + half for n in song.REFRAINS for half in (0, 4)])
        self.assertEqual(len(set(song.RIG)), 8)
        for c in lamps:
            t, starts = 0.0, []
            for s in c.scenes[1:] + c.scenes[:1]:
                starts.append((t, s.picture))
                t += s.seconds
            for hit in song.HITS:
                self.assertLess(min(abs(at - hit * song.BEAT) for at, _ in starts), .051)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
        for c in self.score.cues:
            if getattr(c, "scenes", None) and not song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 5)

    def test_the_last_refrain_is_haze(self):
        self.assertGreaterEqual(len(self.looks("haze:", 80, 88)), 6)
        self.assertFalse(self.looks("icon:", 80, 88) + self.looks("list:", 80, 88))

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_no_picture_comes_back_the_same(self):
        seen = [(c.look, tuple(map(tuple, c.points))) for c in self.looks("icon:") + self.looks("logo:") + self.looks("title:") + self.looks("yes:")]
        self.assertEqual(len(seen), len(set(seen)))

    def test_the_title_is_whole_on_its_held_word(self):
        titles = self.looks("title:")
        self.assertEqual([round((c.at - song.BAR0) / song.BAR, 3) for c in titles[:4]], [n + song.HELD for n in song.REFRAINS])
        self.assertEqual(len({c.look for c in titles}), len(titles), "never printed the same way twice")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-1 <= late <= 5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        first = {}
        for c in near:
            first.setdefault(c.line, (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT)
        self.assertLess(sum(late > 2.2 for late in first.values()), 5)

    def test_every_answer_is_on_the_crowds_beat(self):
        for c in self.looks("yes:"):
            self.assertAlmostEqual((c.at - song.BAR0) / song.BEAT % 4, 1.6, delta=.01)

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
                    self.assertTrue(all(100 <= v <= 130 for v in cue.cnf[11:13] if v), f"{name}: {cue.label} bends too far to read")

    def test_a_word_is_whole_or_not_there(self):
        self.assertEqual({c.line for c in song.score(PAGE).cues if getattr(c, "text", None) == "QXZ"}, set())
        with patch.object(song, "WORDS", MADE_UP):
            lines = {c.line for c in song.score(PAGE).cues if getattr(c, "text", None) == "QXZ"}
        self.assertEqual(lines, set(song.WORDS))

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
        written = {getattr(c, "text", None) for c in self.score.cues}
        self.assertLessEqual({song.ARTIST.upper(), song.TITLE.upper()}, written)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
