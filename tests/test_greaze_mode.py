"""Greaze Mode: the grid, the drops, the drum part the lists play, the lift that climbs, pictures on their lines, the words, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import greaze_mode as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class GreazeMode(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Greaze Mode", "Skepta, Nafe Smallz", "music/greaze-mode.mp3"))
        self.assertAlmostEqual(song.DURATION, 168.4, delta=.01)
        for n, t in [(0, 0), (4, 12.8), (12, 38.4), (24, 76.8), (44, 140.8), (52, 166.4)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_the_other_changes_get_a_new_list_on_the_bar_line(self):
        for n in song.SLAMS:
            hit = next(c for c in self.plain if -.001 <= c.at - song.bar(n) < .1)
            self.assertTrue(show.is_program(hit), hit.label)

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
        """Every step after the first starts on a measured hit (or on the hat in one of the two gaps), and the claps have their own look."""
        for beat, beats in ((0, 4), (.5, 1.3), (3.2, 1.4)):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.V), lambda i: motion.spec(motion.STAR8, color=song.W), beat, beats)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((beat + t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, beats * song.BEAT, delta=.06)
            for at, color in starts[1:]:
                self.assertLess(min(abs(at % 4 - h) for h in (*song.KICKS, *song.CLAPS, *song.HATS, 4)), .08)
                self.assertEqual(color == song.W, min(abs(at % 4 - c) for c in song.CLAPS) < .08)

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

    def test_the_guest_verse_is_beams_only(self):
        inside = [c for c in self.score.cues if song.bar(16) - .001 <= c.at < song.bar(24) - .001 and c.kind != show.BLACKOUT]
        self.assertGreater(len(inside), 20)
        self.assertFalse([c.label for c in inside if "Haze" not in c.label])

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_lift_goes_a_step_higher_each_hook(self):
        seen = [(int(c.at / song.BAR), c.look) for c in self.looks("lift:")]
        self.assertEqual(seen, [(12, "lift:1"), (24, "lift:2"), (45, "lift:3")])
        top = [max(p[1] for p in song.lift(k, song.OIL) if p[2] == art.COLORS["yellow"] and abs(p[0]) < 290) for k in (1, 2, 3)]
        self.assertEqual(top, sorted(top))

    def test_the_title_is_never_printed_the_same_way_twice(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 5)
        self.assertEqual(len({c.look for c in titles}), 5)
        sung = next(c for c in titles if c.line == song.TITLED)
        self.assertAlmostEqual(sung.at, song.bar(9), delta=.1)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 60)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1.2 <= late <= 4.2, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        quiet = {0, 13, 18, 27, 32, 45, 56}                 # pick-ups into a drop, one-word asides and the line under the city
        self.assertEqual(set(range(len(song.ONSETS))) - {c.line for c in near}, quiet)

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters or figures only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                figures = getattr(cue, "look", "") in ("icon:door_number", "icon:pound_nut")
                if (getattr(cue, "text", None) or figures) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_a_word_is_whole_or_not_there(self):
        """With no room for every stroke the picture goes up alone."""
        for c in self.shows.get("the real page", []):
            if getattr(c, "text", None) and getattr(c, "look", "").startswith("icon:"):
                letters = [p for p in c.points if p[1] < -140]
                self.assertGreaterEqual(len(letters), len(song.word(c.text, ("white",), 130, min(310, 64 * len(c.text)), 10 ** 6, 0, -215)))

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
        self.assertIn(song.MAKER, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
