"""No Role Modelz: the grid, the empty frame, the drops, the words that may be shown, and the limits of the projector."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import no_role_modelz as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match one place in it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
NAMES = {"J. COLE", "NO ROLE MODELZ"}
MADE_UP = {key: (line, 1, hashlib.sha256(b"qxz").hexdigest()[:12]) for key, (line, _, _) in song.WORDS.items()}


class NoRoleModelz(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("No Role Modelz", "J. Cole", "music/no-role-modelz.mp3"))
        self.assertAlmostEqual(song.DURATION, 292.799, delta=1.5)
        self.assertEqual(song.BPM, 100)
        for n, t in [(0, .007), (16, 38.407), (40, 96.007), (60, 144.007), (74, 177.607), (90, 216.007), (98, 235.207)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (16, 40, 60, 74, 90, 98))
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
        self.assertGreaterEqual(len(full), 8)

    def test_the_frame_gets_richer_each_time(self):
        motif = [c for c in self.plain if getattr(c, "motif", None)]
        self.assertEqual([c.motif for c in motif], [1, 2, 3, 4])
        self.assertEqual([int((c.at - song.BAR0) / song.BAR) for c in motif], [16, 40, 60, 98])
        self.assertEqual([len(c.points) for c in motif], sorted(len(c.points) for c in motif))

    def test_the_last_frame_is_a_mirror(self):
        looks = [c.look for c in self.bars(110, 113) if hasattr(c, "look")]
        self.assertEqual(looks, ["icon:looking_glass"] * 3)
        self.assertEqual(self.at(36, 2.8).look, "icon:looking_glass", "glimpsed once, long before")

    def test_first_eight_bars_are_haze(self):
        looks = [c.look for c in self.bars(0, 8) if c.at < song.bar(7, 3)]
        self.assertGreaterEqual(len(looks), 12)
        self.assertTrue(all(x.startswith(("haze:", "beam:")) for x in looks), looks)

    def test_the_seeded_drops_get_a_haze_sweep(self):
        self.assertEqual(song.HAZE_DROPS, (40, 90))
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 4)), n)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 5)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:"))}), 20)
        self.assertGreaterEqual(len({x for x in looks if x.startswith("icon:")}), 50)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for name in song.BUILTINS.values():
            c = next(c for c in self.plain if getattr(c, "look", "") == name)
            self.assertGreater(self.plain[self.plain.index(c) + 1].at - c.at, 1.9 * song.BAR)

    def test_no_picture_is_repeated_back_to_back(self):
        frames = [c for c in self.plain if c.kind == show.FRAME]
        for a, b in zip(frames, frames[1:]):
            self.assertNotEqual(a.points, b.points, b.label)

    def test_drops_change_at_least_every_bar(self):
        builtin = {n + i for n in song.BUILTINS for i in (0, 1)}
        for n in song.DROPS:
            counts = {b: len(self.bars(b, b + 1)) for b in range(n, n + 8) if b not in builtin and b != 97}
            self.assertGreaterEqual(min(counts.values()), 2, counts)

    def test_every_line_has_a_picture_of_its_own(self):
        """Except the ones sung into the dark before a drop, over a built-in graphic, or on a list that answers the drums."""
        rows = {c.row for c in self.plain if getattr(c, "row", None) is not None}
        starts = [song.bar(n, beat) for n, beat in song.ONSETS]
        self.assertEqual((len(starts), starts), (118, sorted(starts)))
        for i in set(range(118)) - rows:
            first = [c for c in self.plain if c.at <= starts[i]][-1]
            under = [c for c in self.plain if first.at <= c.at <= starts[i] + 1.2]
            self.assertTrue(any(c.kind == show.BLACKOUT or show.is_program(c) or "jester" in c.label for c in under), f"line {i}, {song.where(starts[i])}")

    def test_pictures_land_near_their_line(self):
        for c in self.plain:
            row = getattr(c, "row", None)
            if row is None:
                continue
            start = song.bar(*song.ONSETS[row])
            end = song.bar(*song.ONSETS[row + 1]) if row < 117 else song.bar(106)
            self.assertGreaterEqual(c.at, start - 1.2 * song.BEAT, c.label)
            self.assertLess(c.at, end + 1.5 * song.BEAT, c.label)

    def test_credits_then_dark(self):
        self.assertEqual({c.text for c in self.plain if getattr(c, "text", None)}, NAMES)
        self.assertEqual(set(song.OWN_WORDS), NAMES)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [c.text for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, ["QXZ"] * len(song.WORDS))
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)      # the show's own digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        self.assertEqual(song.slots()[1], [])
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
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
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 2 * song.BAR + .1)

    def test_lists_open_on_time(self):
        for cues in (self.plain, self.paged):
            for label, late in late_openings(cues):
                self.assertLess(late, .55, label)

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 140, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.plain))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
