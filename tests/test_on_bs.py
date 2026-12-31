"""On BS: the grid, the growing hand of cards, the calls of the hook, the words that may be shown, and the limits."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import on_bs as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match one place in it.
PAGE = "\n".join([f"{song.CREDITS[0]} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {key: (line, 1, hashlib.sha256(b"qxz").hexdigest()[:12]) for key, (line, _, _) in song.WORDS.items()}
OWN = {"ON BS", "DRAKE", "21 SAVAGE", "BS", "ALL IN"}


class OnBS(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("On BS", "Drake, 21 Savage", "music/on-bs.mp3"))
        self.assertAlmostEqual(song.DURATION, 261.543, delta=1.5)
        self.assertEqual(song.BPM, 79)
        for n, t in [(0, .017), (20, 60.776), (32, 97.232), (44, 133.688), (56, 170.143), (64, 194.447)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (20, 32, 44, 56))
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
        self.assertGreaterEqual(len(full), 7)

    def test_the_hand_grows_by_a_card_at_each_drop(self):
        motif = [c for c in self.plain if getattr(c, "motif", None)]
        self.assertEqual([c.motif for c in motif], [1, 2, 3, 4, 5, 12])
        self.assertEqual([int((c.at - song.BAR0) / song.BAR + 1e-6) for c in motif], [1, 20, 32, 44, 56, 62])

    def test_the_hook_is_answered(self):
        """A drawing lands on the first call of every bar of both hooks (beat 1.93), but for the two shown after it."""
        for first in (32, 56):
            for n in range(first, first + 7):
                c = self.at(n, 1.93)
                self.assertEqual(c.kind, show.FRAME, c.label)
        ways = [c.label for c in self.plain if getattr(c, "text", None) == "BS"]
        self.assertEqual((len(ways), len(set(ways))), (3, 3), "never set the same way twice")

    def test_the_speech_is_haze_only(self):
        first, end = song.HAZE_BARS
        looks = [getattr(c, "look", "") for c in self.bars(first, end)]
        self.assertGreaterEqual(end - first, 8)
        self.assertGreaterEqual(len(set(looks)), 16)
        self.assertTrue(all(x.startswith(("haze:", "beam:")) for x in looks), looks)

    def test_the_seeded_drops_get_a_haze_sweep(self):
        self.assertEqual(song.HAZE_DROPS, (20, 44))
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 4)), n)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 5)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:"))}), 25)
        self.assertGreaterEqual(len({x for x in looks if x.startswith("icon:")}), 45)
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
            counts = {b: len(self.bars(b, b + 1)) for b in range(n, n + 8)}
            self.assertGreaterEqual(min(counts.values()), 2, counts)

    def test_every_line_has_a_picture(self):
        """Except lines under beams, a built-in graphic, the hand of cards or the names."""
        rows = {c.row for c in self.plain if getattr(c, "row", None) is not None}
        starts = [song.bar(n, beat) for n, beat in song.ONSETS]
        self.assertEqual((len(starts), starts), (82, sorted(starts)))
        self.assertLessEqual(set(range(82)) - rows, {18, 30, 53, 59, 66, 69, 70, 76, 77, 79})

    def test_pictures_land_near_their_line(self):
        for c in self.plain:
            row = getattr(c, "row", None)
            if row is None:
                continue
            start = song.bar(*song.ONSETS[row])
            end = song.bar(*song.ONSETS[row + 1]) if row < 81 else song.DURATION
            self.assertGreaterEqual(c.at, start - 1.2 * song.BEAT, c.label)
            self.assertLess(c.at, end + 1.5 * song.BEAT, c.label)

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, OWN)
        self.assertEqual(set(song.OWN_WORDS), OWN)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_a_card_with_a_word_never_turns_over(self):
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
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 1.5 * song.BAR)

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
