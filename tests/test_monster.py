"""Monster: the grid, the shadow that grows, the word the voice leaves out, the words that may be shown, and the limits."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import monster as song
from tests.test_list_opening import late_openings
from tools.render_video import speed

# A made-up page of the right length, and digests made up to match one place in it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {key: (line, 1, hashlib.sha256(b"qxz").hexdigest()[:12]) for key, (line, _, _) in song.WORDS.items()}
OWN = {"MONSTER", "NINES"}


class Monster(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "WORDS", MADE_UP):
            cls.paged = song.cues(PAGE)

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end):
        return [c for c in self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def in_rainbow(self, c):
        return song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Monster", "Nines", "music/monster.mp3"))
        self.assertAlmostEqual(song.DURATION, 164.454, delta=.01)
        self.assertEqual(song.BPM, 83)
        for n, t in [(0, .147), (4, 11.713), (13, 37.737), (21, 60.870), (37, 107.135), (45, 130.268)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (4, 13, 21, 37, 45))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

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
        self.assertGreaterEqual(len(full), 6)

    def test_the_shadow_grows_with_the_bass(self):
        """More of the monster can be seen after each return of the bass, and at the end it is small."""
        most = [max(c.stage for c in self.bars(a, b) if getattr(c, "stage", None) is not None) for a, b in ((0, 13), (13, 20), (21, 28), (37, 44), (45, 51))]
        self.assertEqual(most, [1, 2, 3, 4, 5])
        self.assertEqual({c.stage for c in self.bars(51, 56) if getattr(c, "stage", None) is not None}, {0})

    def test_the_wall_answers_where_the_voice_leaves_the_word_out(self):
        self.assertEqual(song.GAPS, (23, 27, 47, 51))
        for n in song.GAPS:
            c = self.at(n, song.GAP_BEAT)
            dark = self.plain[self.plain.index(c) - 1]
            self.assertEqual((c.look, dark.kind), ("gap", show.BLACKOUT))
            self.assertGreater(c.at - dark.at, song.BEAT)

    def test_the_title_is_set_a_new_way_each_time(self):
        titles = [c for c in self.plain if getattr(c, "text", None) == "MONSTER"]
        self.assertEqual(len({c.look for c in titles}), 6)
        self.assertEqual([round((c.at - song.BAR0) / song.BAR - .7625, 3) for c in titles[:4]], [22, 26, 46, 50])

    def test_the_torch_is_haze_only(self):
        first, end = song.HAZE_BARS
        looks = [getattr(c, "look", "") for c in self.bars(first, end)]
        self.assertGreaterEqual(end - first, 8)
        self.assertGreaterEqual(len(set(looks)), 16)
        self.assertTrue(all(x.startswith(("haze:", "beam:")) for x in looks), looks)

    def test_the_seeded_drops_get_a_haze_sweep(self):
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 4)), n)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:"))}), 25)
        self.assertGreaterEqual(len({x for x in looks if x.startswith("icon:")}), 35)
        self.assertEqual(len(song.BUILTINS), 2)
        for name in song.BUILTINS.values():
            c = next(c for c in self.plain if getattr(c, "look", "") == name)
            self.assertGreater(self.plain[self.plain.index(c) + 1].at - c.at, song.BAR)

    def test_no_picture_is_repeated_back_to_back(self):
        frames = [c for c in self.plain if c.kind == show.FRAME]
        for a, b in zip(frames, frames[1:]):
            self.assertNotEqual(a.points, b.points, b.label)

    def test_drops_change_at_least_twice_a_bar(self):
        for n in song.DROPS:
            counts = {b: len(self.bars(b, b + 1)) for b in range(n, n + 4)}
            self.assertGreaterEqual(min(counts.values()), 2, counts)

    def test_every_line_has_a_picture(self):
        rows = {c.row for c in self.plain if getattr(c, "row", None) is not None}
        starts = [song.bar(n, beat) for n, beat in song.ONSETS]
        self.assertEqual((len(starts), starts), (51, sorted(starts)))
        self.assertEqual(set(range(51)) - rows, {0, 41}, "only the two under a built-in graphic")

    def test_pictures_land_near_their_line(self):
        for c in self.plain:
            row = getattr(c, "row", None)
            if row is None:
                continue
            start = song.bar(*song.ONSETS[row])
            end = song.bar(*song.ONSETS[row + 1]) if row < 50 else song.DURATION
            self.assertGreaterEqual(c.at, start - 1.2 * song.BEAT, c.label)
            self.assertLess(c.at, end + 1.5 * song.BEAT, c.label)

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, OWN)
        self.assertEqual(set(song.OWN_WORDS), OWN)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_words_never_turn_over(self):
        for cues in (self.plain, self.paged):
            for c in cues:
                if getattr(c, "text", None):
                    self.assertEqual((c.cnf[7], c.cnf[8]), (0, 0), f"{c.label} would be read backwards")

    def test_only_the_expected_words_leave_the_page(self):
        shown = [c.text for c in self.paged if getattr(c, "text", None) and c.text not in OWN]
        self.assertEqual(shown, ["QXZ"] * len(song.WORDS))
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, OWN)      # the show's own digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        self.assertEqual(song.slots()[1], [])
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in OWN]
        self.assertIn(len(shown), (0, len(song.WORDS)))
        self.assertEqual(song.score().missed, [])

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", PAGE + "\nzkq" * 50):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged, song.cues()):
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, c.label)
                self.assertLess(prev.at, c.at)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), min(160, art.DRAW_POINT_BUDGET))
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 1.65 * song.BAR)

    def test_nothing_that_travels_tears(self):
        """A scrolled point comes back in at the far side when it passes 400, and drags its line across the wall."""
        for c, after in zip(self.plain, self.plain[1:]):
            if c.kind != show.FRAME or getattr(c, "look", "").startswith("haze:"):
                continue
            for axis, channel in ((0, 9), (1, 10)):
                if c.cnf[channel]:
                    gone = 140 * speed(c.cnf[channel]) * (after.at - c.at)
                    self.assertLess(max(p[axis] for p in c.points) + gone, 400, c.label)

    def test_lists_open_on_time(self):
        for cues in (self.plain, self.paged):
            for label, late in late_openings(cues):
                self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
