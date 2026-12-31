"""I Know There's Gonna Be (Good Times): the grid, the bass, the sound system that grows, the words that may be shown, and the projector's limits."""
import hashlib
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion, settings
from shows.tracks import good_times_jamie_xx as song
from tests.test_list_opening import late_openings

# A made-up page of the right length: nonsense, the same on every line.
PAGE = "\n".join(["Zkq - " + song.TITLE, *["zkq qxz vwq qzx"] * len(song.SUNG)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
NAMES = {"GOOD", "GOOD TIMES", "JAMIE XX", "POPCAAN", "YOUNG THUG", "JAMIE XX YOUNG THUG POPCAAN", song.TITLE.upper()}


class GoodTimes(unittest.TestCase):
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
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO),
                         ("I Know There's Gonna Be (Good Times)", "Jamie xx, Young Thug, Popcaan", "music/good-times-jamie-xx.mp3"))
        self.assertAlmostEqual(song.DURATION, 213.631, delta=.05)
        self.assertEqual(song.BPM, 89.5)
        for n, t in [(0, 2.15), (8, 23.603), (24, 66.508), (36, 98.686), (52, 141.591), (60, 163.044), (72, 195.223)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.002)

    def test_every_drop_comes_out_of_the_dark_on_the_bar_line(self):
        self.assertEqual(song.DROPS, (8, 24, 36, 52, 60, 72))
        for n in song.DROPS:
            hit = self.at(n)
            dark = self.plain[self.plain.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - dark.at, song.BLACKOUT, places=3)

    def test_the_beams_step_on_the_bass(self):
        lists = [c for c in self.plain if getattr(c, "look", "") == "bass"]
        self.assertGreaterEqual(len(lists), 30)
        for c in lists:
            scenes = c.scenes[1:] + c.scenes[:1]                 # a list opens on its second scene
            edges, t = [], c.at
            for s in scenes:
                edges.append(t)
                t += s.seconds
            self.assertTrue(c.hits, c.label)
            n = next(n for n in range(-1, 80) if song.bar(n) - .02 <= c.at < song.bar(n + 1) - .02)
            for h in c.hits:
                self.assertIn(h % 16, song.thumps(n + h // 16), c.label)
                self.assertLess(min(abs(e - song.bar(n, h / 4)) for e in edges), .07, f"{c.label}: thump {h}")

    def test_rainbow_only_at_the_peak(self):
        for c in self.plain:
            if self.in_rainbow(c):
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len({p[2] for p in c.points if p[2]}), 3, c.label)
            elif show.is_program(c):
                self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in c.scenes), c.label)
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes}), 3, c.label)
        full = [c for c in self.plain if self.in_rainbow(c) and c.kind == show.FRAME and len({p[2] for p in c.points if p[2]}) >= 5]
        self.assertGreaterEqual(len(full), 8)

    def test_the_sound_system_only_grows(self):
        stacks = [c for c in self.plain if getattr(c, "look", "") == "stack"]
        stages = [c.stage for c in stacks]
        self.assertEqual(stages, sorted(stages))
        self.assertEqual(set(stages), set(range(len(song.STAGES))))
        for n in (8, 24, 36, 52, 60):
            self.assertTrue(any(getattr(c, "look", "") == "stack" for c in self.bars(n, n + 4)), n)

    def test_the_title_words_never_look_the_same_twice(self):
        looks = [c.look for c in self.plain if getattr(c, "look", "").startswith("title:")]
        self.assertGreaterEqual(len(looks), 7)
        self.assertEqual(len(looks), len(set(looks)))

    def test_dusk_is_haze(self):
        cues = [c for c in self.plain if song.bar(song.HAZE_FROM) <= c.at < song.bar(song.HAZE_END)]
        looks = [getattr(c, "look", "") for c in cues if c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(looks), 12)
        self.assertTrue(all(x.startswith(("haze:", "reel:", "beam:")) or x in ("bass", "riser") for x in looks), looks)

    def test_the_drops_drawn_for_haze_get_it(self):
        self.assertTrue(set(song.HAZE_DROPS) <= set(song.DROPS))
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.bars(n, n + 2)), n)

    def test_variety(self):
        looks = [getattr(c, "look", "") for c in self.plain]
        self.assertGreaterEqual(len({x for x in looks if x.startswith("logo:")}), 4)
        self.assertGreaterEqual(len({x for x in looks if x.startswith(("beam:", "haze:", "geo:", "reel:"))}), 8)
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for ((n, beat), name), beats in zip(song.BUILTINS.items(), (8, 6)):
            c = self.at(n, beat)
            self.assertEqual(c.look, name)
            self.assertAlmostEqual(self.plain[self.plain.index(c) + 1].at - c.at, beats * song.BEAT, places=3)

    def test_drops_change_every_half_bar(self):
        for first, end in ((8, 12), (36, 40), (52, 56), (60, 68)):
            counts = [len(self.bars(n, n + 1)) for n in range(first, end)]
            self.assertGreaterEqual(min(counts), 1, counts)          # one only where the title words close the peak
            self.assertLessEqual(counts.count(1), 1, counts)
            self.assertGreaterEqual(sum(counts), 2.4 * len(counts), counts)

    def test_credits_then_dark(self):
        shown = {c.text for c in self.plain if getattr(c, "text", None)}
        self.assertEqual(shown, NAMES)
        self.assertEqual([c.text for c in self.plain if getattr(c, "text", None)][-2:], ["JAMIE XX YOUNG THUG POPCAAN", song.TITLE.upper()])
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION)
        self.assertGreater(self.plain[-1].at, song.DURATION - 3)

    def test_only_the_expected_words_leave_the_page(self):
        shown = [(round(c.at, 3), c.text) for c in self.paged if getattr(c, "text", None) and c.text not in NAMES]
        self.assertEqual(shown, [(round(song.bar(*at), 3), "QZX") for at in sorted(song.VOCALS)])
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, NAMES)      # the real digests: no match
        for c in self.paged:
            self.assertFalse([w for w in NONSENSE if w in c.label.lower()], c.label)
        for words in (False, True):
            self.assertFalse([w for w in NONSENSE if w in song.slot_report(PAGE, words=words).lower()])
        self.assertEqual([c.at for c in self.paged], [c.at for c in self.plain])

    def test_every_word_has_its_picture_waiting(self):
        for n, beat in song.VOCALS:
            self.assertTrue(self.at(n, beat).look.startswith("icon:"), (n, beat))

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for cues in (self.plain, self.paged):
            for c in cues:
                if getattr(c, "text", None) and c.cnf:
                    self.assertFalse(any(c.cnf[6:11]), c.label)

    def test_page_when_there_is_one(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("the page is optional")
        shown = [c.text for c in song.cues() if getattr(c, "text", None) and c.text not in NAMES]
        self.assertIn(len(shown), (0, len(song.VOCALS)))
        self.assertEqual(len(shown), len(set(shown)))

    def test_the_heading_of_the_page_is_not_a_line(self):
        rows, notes = song.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual({r.text for r in rows}, {"zkq qxz vwq qzx"})

    def test_every_sung_line_gets_its_picture(self):
        starts = [song.bar(n, beat) for n, beat in song.SUNG]
        self.assertEqual(len(starts), 70)
        self.assertEqual(starts, sorted(starts))
        # the line in bar 18 is one of the crude ones: beams on the bass, and no picture
        builtin = [(song.bar(n, beat), song.bar(n + 2, beat)) for n, beat in song.BUILTINS]
        for i, (start, end) in enumerate(zip(starts, starts[1:] + [song.DURATION])):
            if any(a - 2 * song.BEAT <= start and end <= b + 2 * song.BEAT for a, b in builtin):
                continue                                                   # the projector's own drawing has these two bars
            if start >= song.bar(song.HAZE_FROM):
                continue                                                   # words spoken over the haze, and over the credits
            pictures = [c for c in self.plain if (c.kind == show.FRAME or song.SUNG[i] == (18, 1)) and start - .6 * song.BEAT <= c.at < end - .2]
            self.assertTrue(pictures, f"line {i + 1} from {song.where(start)}")

    def test_a_page_of_any_shape_builds(self):
        for page in ("", "one line", "[Verse 1]\nzkq", "[Outro]\nzkq\n[Verse 9]\nzkq", "\n".join(["[Hook]\nzkq"] * 9)):
            self.assertEqual(song.score(page).missed, [])

    def test_limits(self):
        for cues in (self.plain, self.paged):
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
            self.assertLess(max(b.at - a.at for a, b in zip(cues, cues[1:])), 2 * song.BAR + .01)

    def test_no_star_in_a_ring(self):
        """Held still, the projector's star joined to a ring can pass for a pentagram."""
        star = motion.spec(motion.STAR_RING, "arcs")[:2]
        for c in self.plain:
            if show.is_program(c):
                self.assertFalse([s for s in c.scenes if (s.group, s.picture) == star], c.label)

    def test_lists_open_on_time(self):
        for cues in (self.plain, self.paged):
            for label, late in late_openings(cues):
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
