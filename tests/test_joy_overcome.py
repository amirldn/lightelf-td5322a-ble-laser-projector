"""JOY (Overcome): the grid, the break, the sun that gains arms, the hurdles, the words that may be shown, and the projector's limits."""
import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import joy_overcome as song
from tests.test_list_opening import late_openings

# A made-up page of the right length: nonsense, the same on every line.
PAGE = "\n".join(["Zkq - " + song.TITLE, *["zkq qxz vwq qzx"] * 30])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
NAMES = {"JOY", "JOY ANONYMOUS", "JOY OVERCOME"}


class JoyOvercome(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        cls.made_up = {at: (line, -1, hashlib.sha256(b"qzx").hexdigest()[:12]) for at, (line, _, _) in song.VOCALS.items()}
        with patch.object(song, "VOCALS", cls.made_up):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def in_rainbow(self, c):
        return song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("JOY (Overcome)", "Joy Anonymous", "music/joy-overcome.mp3"))
        self.assertAlmostEqual(song.DURATION, 216.547, delta=.01)
        self.assertEqual(song.BPM, 126.0)
        for n, t in [(0, .012), (4, 7.631), (12, 22.869), (28, 53.345), (44, 83.822), (60, 114.298), (85, 161.917), (101, 192.393)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_the_break_is_counted_again_from_the_peak(self):
        """Bar 84 is one bar over, so the fill is on bars 15, 19, 31... and then on 88, 92, 96, 100."""
        fill = song.KICKS[3]
        for n in (15, 19, 31, 47, 63, 75, 88, 92, 96, 100):
            self.assertEqual(tuple(h for h, what in song.strokes(n) if what == "kick"), fill, n)
        self.assertEqual(song.strokes(22), [])
        self.assertEqual({what for _, what in song.strokes(5)}, {"kick"})
        self.assertEqual({what for _, what in song.strokes(38)}, {"snare"})

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (4, 12, 28, 44, 60, 85))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

    def test_the_beams_step_on_the_break(self):
        lists = [c for c in self.plain if getattr(c, "look", "") == "drums"]
        self.assertGreaterEqual(len(lists), 25)
        for c in lists:
            scenes = c.scenes[1:] + c.scenes[:1]                 # a list opens on its second scene
            edges, t = [], c.at
            for s in scenes:
                edges.append(t)
                t += s.seconds
            self.assertTrue(c.hits, c.label)
            n = next(n for n in range(0, 110) if song.bar(n) - .02 <= c.at < song.bar(n + 1) - .02)
            for h in c.hits:
                self.assertIn(h % 16, [x for x, _ in song.strokes(n + int(h // 16))], c.label)
                self.assertLess(min(abs(e - song.bar(n, h / 4)) for e in edges), .07, f"{c.label}: stroke {h}")

    def test_the_sun_only_gains_arms(self):
        suns = [c for c in self.plain if getattr(c, "look", "") == "sun"]
        self.assertEqual([c.stage for c in suns], list(range(len(song.STAGES))))
        self.assertEqual(list(song.STAGES), sorted(song.STAGES))
        self.assertEqual([round((c.at - song.BAR0) / song.BAR, 2) for c in suns], [12.75, 28.75, 44.75, 60.75, 85.75, 93.75, 101])

    def test_the_hurdles_fall_one_every_half_bar(self):
        shapes = [self.at(n, beat) for n, beat in ((46, 0), (46, 2), (47, 0), (47, 2))]
        self.assertTrue(all(c.look == "icon:hurdle_fall" for c in shapes))
        self.assertEqual(len({str(c.points) for c in shapes}), 4)
        self.assertEqual([self.at(n, b).look for n, b in ((103, 0), (103, 3), (104, 2))], ["icon:flat_bridge"] * 3)

    def test_the_title_word_never_looks_the_same_twice(self):
        looks = [c.look for c in self.plain if getattr(c, "look", "").startswith("title:")]
        self.assertEqual(sorted(looks), [f"title:{k}" for k in range(5)])

    def test_rainbow_only_at_the_peak(self):
        for c in self.plain:
            if self.in_rainbow(c):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        full = [c for c in self.plain if self.in_rainbow(c) and c.kind == show.FRAME and len({p[2] for p in c.points if p[2]}) >= 5]
        self.assertGreaterEqual(len(full), 8)

    def test_the_mist_is_haze(self):
        cues = [c for c in self.plain if song.bar(song.HAZE_FROM) <= c.at < song.bar(song.HAZE_END)]
        looks = [getattr(c, "look", "") for c in cues if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(looks), 11)
        self.assertGreaterEqual(len(set(looks)), 11)
        self.assertTrue(all(x.startswith(("haze:", "beam:")) for x in looks), looks)

    def test_the_drops_drawn_for_haze_get_it(self):
        self.assertTrue(song.HAZE_DROPS and set(song.HAZE_DROPS) <= set(song.DROPS))
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 2)), n)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        logos = [x for x in looks if x.startswith("logo:")]
        self.assertGreaterEqual(len(logos), 4)
        self.assertEqual(len(logos), len(set(logos)))
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 8)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for (n, beat), name in song.BUILTINS.items():
            c = self.at(n, beat)
            self.assertEqual(c.look, name)
            self.assertGreaterEqual(self.plain[self.plain.index(c) + 1].at - c.at, 6 * song.BEAT)

    def test_drops_keep_changing(self):
        for first, end in ((12, 20), (28, 36), (44, 52), (60, 76), (85, 101)):
            quiet = [(song.bar(n, b), song.bar(n + 2, b)) for n, b in song.BUILTINS]
            for a, b in zip(self.bars(first, end), self.bars(first, end)[1:]):
                if not any(x - .01 <= a.at <= y for x, y in quiet):
                    self.assertLessEqual(b.at - a.at, 3.3 * song.BEAT, a.label)

    def test_every_sung_line_gets_its_picture(self):
        self.assertEqual(len(song.SUNG), 25)
        starts = [song.bar(n, beat) for n, beat in song.SUNG.values()]
        self.assertEqual(starts, sorted(starts))
        for line, start in zip(song.SUNG, starts):
            cue = min((c for c in self.plain if c.kind == show.FRAME), key=lambda c: abs(c.at - start))
            self.assertLess(abs(cue.at - start), .1, f"line {line}")
            self.assertEqual(cue.lands[0][2], "whole")

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, NAMES)
        credits = [c for c in self.plain if getattr(c, "look", "") == "credit"]
        self.assertEqual([c.text for c in credits], ["JOY ANONYMOUS", "JOY OVERCOME"])
        for a, b in zip(credits, credits[1:] + [self.plain[-1]]):
            self.assertGreater(b.at - a.at, 1.5 * song.BAR)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertGreater(self.plain[-1].at, song.DURATION - 3)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(*at), 3), "QZX") for at in sorted(song.VOCALS)])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)      # the real digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        self.assertEqual(song.slots()[1], [])
        shown = [c for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
        self.assertIn(len(shown), (0, len(song.VOCALS)))

    def test_the_source_does_not_quote_the_page(self):
        """No four words in a row of the song in the module or here."""
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        words = lambda text: re.findall(r"[a-z']+", text.lower())
        page = [words(line) for line in song.LYRICS_FILE.read_text().splitlines()[1:]]
        runs = {tuple(line[i:i + 4]) for line in page for i in range(len(line) - 3)}
        for path in (Path(song.__file__), Path(__file__)):
            source = words(path.read_text())
            self.assertFalse(runs & {tuple(source[i:i + 4]) for i in range(len(source) - 3)}, path.name)

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for cues in (self.plain, self.paged):
            for c in cues:
                if getattr(c, "text", None) and c.cnf:
                    self.assertFalse(any(c.cnf[6:11]), c.label)

    def test_only_straight_lines_scroll(self):
        """A scrolling curve is torn by a line across the wall where it wraps round."""
        for c in self.plain:
            if c.kind == show.FRAME and any(c.cnf[9:11]):
                self.assertIn(c.look, ("haze:light_sheet_sweep", "haze:harp_sweep"), c.label)

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged):
            self.assertGreaterEqual(cues[0].send_start, 0)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)

    def test_lists_open_on_time(self):
        for label, late in late_openings(self.plain):
            self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)      # the shared kit's limit
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
