"""MONTERO: the grid, the drops, the descent, the horns that become a crown, the words that may be shown, and the projector's limits."""
import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import montero_call_me_by_your_name as song
from tests.test_list_opening import late_openings

NAMES = {"LIL NAS X", "MONTERO"}
NONSENSE = ("zkq", "qxz", "vwq", "zxq")
PAGE = "\n".join(["Zkq - Qxz", *["zkq qxz vwq zxq zkq qxz vwq zxq zkq qxz vwq zxq"] * len(song.ONSETS)])


class Montero(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        cls.paged = song.cues()                 # with the user's page if there is one

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO),
                         ("MONTERO (Call Me By Your Name)", "Lil Nas X", "music/montero-call-me-by-your-name.mp3"))
        self.assertAlmostEqual(song.DURATION, 137.875, delta=.01)
        self.assertEqual(song.BPM, 89.5)
        for n, t in [(2, 6.931), (6, 17.657), (14, 39.110), (18, 49.836), (38, 103.467), (42, 114.193)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)
        self.assertAlmostEqual(song.bar(38) - song.bar(14), 64.3576, delta=.001)      # the second chorus repeats the first

    def test_beam_lists_change_on_the_claps(self):
        looks = [("lines", i, {}) for i in range(8)]
        scenes = song.dembow(looks, 0, 2)
        steps = scenes[1:] + scenes[:1]          # a list opens on its second scene
        edges = [round(sum(s.seconds for s in steps[:i]), 1) for i in range(len(steps))]
        sixteenth = song.BEAT / 4
        for clap in (3, 6):
            self.assertLessEqual(min(abs(e - clap * sixteenth) for e in edges), .051)
        self.assertAlmostEqual(sum(s.seconds for s in steps), 2 * song.BEAT, delta=.051)
        self.assertGreaterEqual(len([c for c in self.plain if getattr(c, "look", "").startswith("beam:")]), 18)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (6, 14, 38, 42))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

    def test_rainbow_only_at_the_peak(self):
        peak = self.bars(song.PEAK, song.PEAK_END)
        for c in self.plain + self.paged:
            if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes}), 3, c.label)
        self.assertGreaterEqual(len([c for c in peak if c.kind == show.FRAME and len({p[2] for p in c.points if p[2]}) >= 5]), 5)

    def test_the_traveller_goes_down_the_beam(self):
        heights = [c.height for c in self.plain if hasattr(c, "height")]
        self.assertGreaterEqual(len(heights), 5)
        self.assertEqual(heights, sorted(heights, reverse=True))
        self.assertGreater(heights[0], 150)
        self.assertLess(heights[-1], -150)
        for c in self.plain:                     # the beam is on the axis the frame turns about
            if hasattr(c, "height"):
                self.assertTrue(any(p[0] == q[0] == 0 and abs(p[1] - q[1]) > 600 for p, q in zip(c.points, c.points[1:])), c.label)
                self.assertGreaterEqual(c.cnf[8], 128)

    def test_eight_bars_led_by_haze(self):
        first, end = song.DESCENT
        self.assertGreaterEqual(end - first, 8)
        for n in range(first, end):
            looks = [getattr(c, "look", "") for c in self.bars(n, n + 1)]
            self.assertGreaterEqual(len([x for x in looks if x.startswith(("haze:", "beam:"))]), 1, looks)
        looks = [getattr(c, "look", "") for c in self.bars(first, end)]
        self.assertGreaterEqual(len([x for x in looks if x.startswith(("haze:", "beam:", "descent"))]) / len(looks), .8)
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 4)))

    def test_the_horns_become_a_crown(self):
        self.assertEqual([c.stage for c in self.bars(song.PEAK, song.PEAK_END) if hasattr(c, "stage")], [1, 2, 3])
        self.assertEqual([c.look for c in self.bars(26, 34)].count("icon:horn_crown"), 2)

    def test_the_strings_are_the_bookends(self):
        strings = [c.count for c in self.plain if getattr(c, "look", "") == "strings"]
        self.assertEqual(strings, [1, 2, 3, 4, 5, 6, 6, 6, 1])
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)
        self.assertGreater(self.plain[-1].at, song.DURATION - 3)

    def test_six_calls_never_the_same_way(self):
        calls = [c for c in self.bars(14, 18) + self.bars(38, 42) if getattr(c, "line", None) in (12, 14, 35, 37)]
        self.assertEqual(len(calls), 6)
        self.assertEqual(len({str(c.points) for c in calls}), len(calls))

    def test_pictures_land_on_their_lines(self):
        first = {}
        for c in self.plain:
            if getattr(c, "line", None) is not None:
                first.setdefault(c.line, c)
        # lines sung over a drop's dark, or over beams and the projector's own graphics on purpose
        self.assertEqual(set(range(len(song.ONSETS))) - set(first), {6, 16, 17, 18, 22, 29, 33, 45, 46, 47})
        for i, c in first.items():
            n, beat = song.ONSETS[i]
            start = song.bar(n, beat)
            start = next((song.bar(d) for d in song.DROPS if start < song.bar(d) <= c.at), start)     # sung into a drop's dark
            late = (c.at - start) / song.BEAT
            self.assertGreaterEqual(late, -.01, c.label)
            self.assertLessEqual(late, 3.3, c.label)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        logos = [x for x in looks if x.startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(set(logos)), len(logos))
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:"))}), 16)
        for n, name in song.BUILTINS.items():
            c = next(c for c in self.plain if abs(c.at - song.bar(n)) < .001)
            self.assertEqual(c.look, name)
            self.assertGreaterEqual(self.plain[self.plain.index(c) + 1].at - c.at, 2.8)
            after = self.plain[self.plain.index(c) + 1:][:2]
            self.assertGreaterEqual(after[1].at - after[0].at, 1.0, "a frame sent just after such a graphic can be lost")

    def test_drops_change_at_least_twice_a_bar(self):
        for n in (14, 38, 42):
            counts = [len([c for c in self.bars(b, b + 1) if c.kind != show.BLACKOUT]) for b in range(n, n + 4)]
            self.assertGreaterEqual(min(counts), 1, counts)
            self.assertGreaterEqual(sum(counts), 10, counts)

    def test_only_allowed_words_leave_the_page(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, NAMES)
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        allowed = {digest for _, digest in song.WORDS.values()}
        for word in {c.text for c in self.paged if getattr(c, "text", None)} - NAMES:
            self.assertIn(hashlib.sha256(word.lower().encode()).hexdigest()[:12], allowed)
            for c in self.paged:
                self.assertNotIn(word.lower(), c.label.lower())
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        rows, notes = song.slots()
        self.assertEqual(notes, [])
        self.assertEqual(len(rows), 48)
        for line in song.WORDS:
            self.assertTrue(song.token(rows, line))
        self.assertEqual(len([c for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]), len(song.WORDS))

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["zkq"] * 90)):
            self.assertEqual(song.score(page).missed, [])

    def test_the_title_is_written_in_the_shows_face(self):
        for c in self.plain:
            if getattr(c, "text", None):
                self.assertIn("Times Italic", c.label)
                self.assertEqual(len({p[2] for p in c.points if p[2]}), 1, "a serif face in one colour")
                self.assertGreaterEqual(len(c.points), 100, c.label)       # fewer and it falls back to the plain face
        held = [self.plain[self.plain.index(c) + 1].at - c.at for c in self.plain if getattr(c, "look", "") == "credit"]
        self.assertEqual(len(held), 2)
        self.assertGreaterEqual(min(held), 2.4)

    def test_limits(self):
        for cues in (self.plain, self.paged):
            self.assertGreaterEqual(len(cues), 120)
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
                self.assertLess(c.at - prev.at, 1.6 * song.BAR, prev.label)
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
                self.assertLessEqual(icons.cost(name, k), 75, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)

    def test_no_word_of_the_page_is_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        code = Path(song.__file__).read_text().lower()
        lines = [re.findall("[a-z']+", x.lower()) for x in song.LYRICS_FILE.read_text().splitlines()[1:]]
        title = re.findall("[a-z]+", song.TITLE.lower())
        flat = " ".join(re.findall("[a-z']+", code))
        for words in lines:
            for i in range(len(words) - 4):
                run = words[i:i + 5]
                if not set(run) <= set(title):
                    self.assertNotIn(" ".join(run), flat)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
