"""The Kiss Me More show: it fits the projector and the song's measured grid, every sung line has its picture on its onset (with
and without a lyrics page), the two planets come nearer at every call and touch once, on the only rainbow, one section belongs to
the haze, and it thanks the artists and ends dark. No lyric is in here: the page tests use a neutral made-up page."""

import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import motion
from shows.tracks import kiss_me_more as song

bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
PAGE = "\n".join(["A placeholder header"] + [f"alpha bravo{n} glow" for n in range(len(song.ROLES))])


def colours(cue) -> set:
    return {p[2] for p in cue.points or [] if p[2]}


def rainbow(cue) -> bool:
    if cue.kind == show.FRAME:
        return len(colours(cue)) > 3
    return any(s.channels.get("flow", 0) >= 128 or s.channels.get("color") == motion.OWN for s in getattr(cue, "scenes", []))


class KissMeMore(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.ours = song.cues("")
        with patch.dict(song.KEYWORDS, {r: song._print("glow") for r in ("a0.0", "v1.2", "a2.0")}, clear=True):
            cls.paged = song.cues(PAGE)
        cls.both = (cls.ours, cls.paged)

    def test_the_song_contract(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Kiss Me More (feat. SZA)", "Doja Cat, SZA"))
        self.assertEqual(song.AUDIO, "music/kiss-me-more.mp3")
        self.assertAlmostEqual(song.DURATION, 208.666, delta=1.5)

    def test_the_grid_is_the_one_measured(self):
        for n, seconds in ((0, 0.394), (12, 26.34), (28, 60.94), (44, 95.53), (64, 138.77), (76, 164.72), (92, 199.32)):
            self.assertAlmostEqual(bar(n), seconds, delta=0.01)

    def test_it_fits_the_wire_and_the_wall(self):
        for cues in self.both:
            self.assertGreater(len(cues), 150)
            for cue in cues:
                if cue.slack is not None:
                    self.assertGreaterEqual(cue.slack, 0.1 - 1e-6, cue.label)
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                    self.assertEqual(cue.cnf[5], 0, cue.label)
                    self.assertTrue(cue.cnf[11] or any(v >= 128 for v in cue.cnf[6:11]), f"still: {cue.label}")
                elif show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes if hasattr(cue, "scenes") else []), 20, cue.label)

    def test_nothing_was_left_out(self):
        self.assertEqual(song.score("").missed, [])
        self.assertEqual(song.score(PAGE).missed, [])
        self.assertEqual(song.score().missed, [])

    def test_every_line_has_a_picture_whole_on_its_onset(self):
        self.assertEqual(len(song.ROLES), 66)
        for cues in (*self.both, song.cues()):
            for role, (n, beat) in song.AT.items():
                mine = [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                if role == "b1.5":                 # the built-in tunnel is already running when this line comes
                    self.assertLess(mine[0].at, bar(n, beat))
                    continue
                self.assertAlmostEqual(mine[0].at, bar(n, song.ANSWERED.get(role, beat)), delta=0.02, msg=role)
                self.assertTrue(mine[0].names or mine[0].text, role)

    def test_the_repeats_sit_thirty_two_bars_apart_and_look_different(self):
        for role in ("a{}.0", "a{}.1", "a{}.2"):
            spots = [song.AT[role.format(p)] for p in range(3)]
            self.assertEqual({(n - c, beat) for (n, beat), c in zip(spots, song.CHORUS)}.__len__(), 1)
            shown = [next(c.names for c in self.ours if getattr(c, "role", None) == role.format(p)) for p in range(3)]
            self.assertEqual(len(set(shown)), 3, role)

    def test_the_planets_come_nearer_and_touch_once_on_the_peak(self):
        self.assertEqual(sorted(song.GAPS, reverse=True), list(song.GAPS))
        for p in range(3):
            i = next(i for i, c in enumerate(self.ours) if getattr(c, "role", None) == f"call{p}")
            self.assertLessEqual(len(self.ours[i].points), 40)
            hit = self.ours[i + 1]
            self.assertAlmostEqual(hit.at, bar(song.CHORUS[p]), delta=0.005)

    def test_it_is_dark_before_every_drop(self):
        for cues in self.both:
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < 0.005)
                hit = cues[i]
                if hit.kind == show.FRAME:         # a dark lead inside the frame, after a call of two tiny circles
                    dark = next(k for k, p in enumerate(hit.points) if p[2]) / motion.WIRE
                    self.assertGreaterEqual(dark, 0.2, hit.label)
                else:
                    self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                    self.assertAlmostEqual(hit.at - cues[i - 1].at, 1.14, delta=0.01)

    def test_one_rainbow(self):
        for cues in self.both:
            hot = [c for c in cues if rainbow(c)]
            self.assertGreaterEqual(len(hot), 8)
            for c in hot:
                self.assertTrue(bar(song.PEAK) - 0.01 <= c.at < bar(song.PEAK_END), c.label)

    def test_eight_bars_belong_to_the_haze(self):
        first, last = song.HAZE
        self.assertGreaterEqual(last - first, 8)
        inside = [c for c in self.ours if bar(first) - 0.01 <= c.at < bar(last)]
        self.assertGreaterEqual(len(inside), 12)
        self.assertTrue(all(c.id.startswith(("haze:", "prog:")) for c in inside), [c.label for c in inside])

    def test_logos_builtins_and_line_looks(self):
        knots = [c for c in self.ours if c.id.startswith("logo:") or "knot" in getattr(c, "names", ())]
        self.assertGreaterEqual(len({c.id or c.label for c in knots}), 4)
        for first, last, look in song.BUILTINS:
            i = next(i for i, c in enumerate(self.ours) if c.id == look or look in c.label or c.at == bar(first))
            self.assertAlmostEqual(self.ours[i].at, bar(first), delta=0.01)
            self.assertGreaterEqual(self.ours[i + 1].send_start - self.ours[i].at, 2.0)
        looks = {c.id for c in self.ours if c.id.startswith(("haze:", "geo:", "reel:", "seq:"))}
        self.assertGreaterEqual(len(looks), 8)

    def test_it_keeps_moving(self):
        for cues in self.both:
            spans = [(bar(a), bar(b)) for a, b, _ in song.BUILTINS]
            for a, b in zip(cues, cues[1:]):
                if a.at < bar(91) and not any(lo - 0.01 <= a.at < hi for lo, hi in spans):
                    self.assertLessEqual(b.at - a.at, 1.25 * BAR, a.label)

    def test_the_page_stays_private(self):
        joined = [c for c in self.paged if getattr(c, "text", None) == "(page)"]
        self.assertGreaterEqual(len(joined), 2)
        for cues, page in ((self.paged, PAGE), (song.cues(), None)):
            for word in song.page_words(page).values():
                for c in cues:
                    self.assertIsNone(re.search(rf"\b{word}\b", c.label, re.I), c.at)
        self.assertNotIn("glow", song.slot_report(PAGE))

    def test_it_knows_the_real_page(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        self.assertEqual(set(song.page_words()), set(song.KEYWORDS))

    def test_the_thanks_and_the_dark(self):
        shown = [c.text for c in self.ours if getattr(c, "text", None) in song.CREDITS and c.at >= bar(92)]
        self.assertEqual(shown, list(song.CREDITS))
        self.assertEqual(self.ours[-1].kind, show.BLACKOUT)
        self.assertLess(self.ours[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
