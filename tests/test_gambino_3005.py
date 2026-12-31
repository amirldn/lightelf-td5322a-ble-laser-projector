"""3005: the grid, the wheel, the seat's story, the two drops, the clock, the words that may be shown, and the projector's limits."""
import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, settings
from shows.tracks import gambino_3005 as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.SUNG)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {at: (line, 1, hashlib.sha256(b"qxz").hexdigest()[:12]) for at, (line, _, _) in song.WORDS.items()}


def colours(c):
    return {p[2] for p in c.points if p[2]}


class Gambino3005(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plain = song.cues("")
        with patch.object(song, "WORDS", MADE_UP):
            cls.paged = song.cues(PAGE)
        cls.shows = {"no page": cls.plain, "made-up page": cls.paged}
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def at(self, n, beat=0.0):
        return next(c for c in self.plain if abs(c.at - song.bar(n, beat)) < .001)

    def bars(self, first, end, cues=None):
        return [c for c in cues or self.plain if song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def looks(self, prefix, first=0, end=99):
        return [c for c in self.bars(first, end) if getattr(c, "look", "").startswith(prefix)]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("3005", "Childish Gambino", "music/gambino-3005.mp3"))
        self.assertAlmostEqual(song.DURATION, 234.215, delta=.05)
        for n, t in [(0, .008), (8, 23.141), (32, 92.538), (64, 185.068), (76, 219.767), (80, 231.334)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_nothing_is_left_out(self):
        self.assertEqual(song.score("").missed, [])
        self.assertEqual(song.score().missed, [])
        for page in ("one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual([(c.at, c.label) for c in song.cues(page)], [(c.at, c.label) for c in self.plain])

    def test_both_drops_are_lists_out_of_the_dark_on_the_bar_line(self):
        for name, cues in self.shows.items():
            for n in song.DROPS:
                hit = next(c for c in cues if abs(c.at - song.bar(n)) < .001)
                dark = cues[cues.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT, name)
                self.assertTrue(1 <= hit.at - dark.at <= 1.5, name)

    def test_blue_white_amber_until_the_rainbow(self):
        allowed = {art.COLORS[c] for c in song.BEFORE_PEAK}
        for name, cues in self.shows.items():
            for c in cues:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.PEAK_END) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(colours(c), allowed, f"{name}: {c.label}")
                    self.assertLessEqual(len(colours(c)), 3, f"{name}: {c.label}")
                elif show.is_program(c) and getattr(c, "look", "") not in song.BUILTINS.values():
                    self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        full = [c for c in self.bars(song.PEAK, song.PEAK_END) if c.kind == show.FRAME and len(colours(c)) >= 5]
        self.assertGreaterEqual(len(full), 8)

    def test_the_wheel_comes_back_and_keeps_changing(self):
        wheels = [c for c in self.plain if getattr(c, "look", "") in ("wheel", "wheels", "clock", "logo:in the wheel", "icon:ferris_wheel", "stab:wheel")]
        self.assertGreaterEqual(len(wheels), 20)
        for first, end in ((0, 4), (4, 8), (8, 24), (32, 36), (40, 56), (56, 60), (60, 64), (64, 72), (76, 80)):
            self.assertTrue([c for c in wheels if c in self.bars(first, end)], (first, end))

    def test_the_seat_is_shared_in_the_end(self):
        """Alone, then with the bear, in every hook that is drawn; together at the last."""
        for n in (4, 32):
            self.assertIn("alone", self.at(n + 1, 2.2).label)
            self.assertIn("bear", self.at(n + 2, .2).label)
        self.assertIn("the bear, alone", self.at(57, 2.2).label)
        self.assertIn("heads together", self.at(78, 2).label)

    def test_the_clock_strikes_twelve_on_the_shouts(self):
        hours = [c for c in self.plain if hasattr(c, "hour")]
        self.assertEqual([c.hour for c in hours], list(range(1, 13)))
        for a, b in zip(hours, hours[1:]):
            self.assertAlmostEqual(b.at - a.at, song.BEAT, places=3)
        self.assertAlmostEqual(hours[-1].at, song.bar(63, 1.5), places=3)
        self.assertEqual(self.plain[self.plain.index(hours[-1]) + 1].kind, show.BLACKOUT)

    def test_every_shout_is_answered(self):
        """Fifteen shouts after a hook, a beat apart: something lands on each until the riser or the last cut."""
        for first, count in ((24, 12), (56, 15), (64, 15)):
            for n in song.SHOUTS[:count]:
                self.assertTrue([c for c in self.plain if abs(c.at - song.bar(first + n)) < .001], (first, n))

    def test_eight_bars_of_haze(self):
        inside = [c for c in self.bars(*song.HAZE) if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(inside), 18)
        self.assertTrue(all(c.look.startswith(("haze:", "riser")) for c in inside), [c.look for c in inside])
        self.assertFalse([c for c in inside if getattr(c, "text", None)])

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertGreaterEqual(len({c.look for c in self.plain if getattr(c, "look", "").startswith(("beam:", "haze:", "stab:", "star", "lattice"))}), 12)
        self.assertGreaterEqual(len({c.look for c in self.looks("icon:")}), 40)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for n, name in song.BUILTINS.items():
            c = self.at(n)
            self.assertEqual(c.look, name)
            self.assertAlmostEqual(self.plain[self.plain.index(c) + 1].at - c.at, 2 * song.BAR, places=3)

    def test_the_drops_never_stand_still(self):
        for first, end in ((32, 36), (64, 72)):
            for a, b in zip(self.bars(first, end), self.bars(first, end)[1:]):
                self.assertLess(b.at - a.at, 2.6 * song.BEAT, a.label)

    def test_every_sung_line_gets_a_picture_or_a_beam(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 80)
        self.assertEqual(starts, sorted(starts))
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.bar(76)])):
            if song.bar(36) - .001 <= start < song.bar(38):
                continue                                          # the projector's own calendar has these two bars
            self.assertTrue([c for c in self.plain if c.kind != show.BLACKOUT and start - 1.1 * song.BEAT <= c.at < end - .2], f"line {i} from {song.where(start)}")

    def test_the_number_is_never_printed_the_same_way_twice(self):
        titles = [c for c in self.plain if "THE NUMBER" in c.label]
        self.assertEqual(len(titles), 6)
        self.assertEqual(len({c.label for c in titles}), 6)
        for n in (4, 32, 56, 64):                                 # sung in the last bar of a hook
            self.assertTrue([c for c in titles if song.bar(n + 3, 1.7) < c.at < song.bar(n + 3, 3.3)], n)

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for c in cues:
                if getattr(c, "text", None) and c.cnf:
                    self.assertFalse(any(c.cnf[6:9]), f"{name}: {c.label}")

    def test_the_words_shown(self):
        ours = set(song.OWN_WORDS)
        self.assertLessEqual({c.text for c in self.plain if getattr(c, "text", None)}, ours)
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])
        for name, cues in self.shows.items():
            shown = [c for c in cues if getattr(c, "text", None) and c.text not in ours]
            self.assertLessEqual(len(shown), len(song.WORDS))
            for c in shown:
                self.assertNotIn(c.text.lower(), re.findall(r"[a-z]+", c.label.lower()), "a word of the page in a label")
            if name == "made-up page":
                self.assertEqual(len(shown), len(song.WORDS))
        self.assertFalse([w for c in self.paged for w in NONSENSE if w in c.label.lower()])
        self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE).lower()])

    def test_limits(self):
        for name, cues in self.shows.items():
            for prev, c in zip(cues, cues[1:]):
                self.assertGreaterEqual(c.slack, .1, f"{name}: {c.label}")
                self.assertLess(prev.at, c.at)
                self.assertLess(c.at - prev.at, 2 * song.BAR + .01)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, "no size pulse")
                    self.assertTrue(any(c.cnf[6:]), f"{c.label}: nothing moves")
                elif show.is_program(c):
                    self.assertLessEqual(len(c.scenes), 20)
            for label, late in late_openings(cues):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_own_pictures(self):
        for name, icon in song.MINE.items():
            self.assertIn(name, icons.FACTS)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=330)), 340, name)

    def test_credits_and_the_dark_at_the_end(self):
        texts = [getattr(c, "text", None) for c in self.plain]
        self.assertIn("CHILDISH GAMBINO", texts)
        self.assertIn(song.TITLE, texts)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)

    def test_without_the_logo_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual([c.at for c in public], [c.at for c in self.plain])
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)


if __name__ == "__main__":
    unittest.main()
