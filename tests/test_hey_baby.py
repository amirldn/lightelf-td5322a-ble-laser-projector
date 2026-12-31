"""Hey Baby: the grid, the drops and breaths, the drums and plucks the lists play, what the voice brings, the projector's limits."""
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import hey_baby as song
from tests.test_list_opening import late_openings


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


def steps(scenes):
    """[(beat the step starts on, the step)] of a list, in the order it plays (a list starts at its second scene)."""
    out, t = [], 0.0
    for s in scenes[1:] + scenes[:1]:
        out.append((t / song.BEAT, s))
        t += s.seconds
    return out


class HeyBaby(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.every = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if (getattr(c, "look", None) or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def bars_of(self, prefix):
        return [round((c.at - song.BAR0) / song.BAR, 2) for c in self.looks(prefix)]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Hey Baby", "Submorphics", "music/hey-baby.mp3"))
        self.assertAlmostEqual(song.DURATION, 241.502, delta=.05)
        for n, t in [(0, .098), (32, 44.236), (64, 88.374), (96, 132.512), (112, 154.581), (144, 198.719)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in song.DROPS:
            hit = next(c for c in self.every if abs(c.at - song.bar(n)) < .001)
            dark = self.every[self.every.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_the_empty_beat_is_dark_and_the_snare_brings_the_light_back(self):
        for n in song.BREATHS:
            before = next(c for c in self.score.cues if abs(c.at - song.bar(n - 1)) < .001)
            for beat, s in steps(before.scenes):
                self.assertEqual(s.group == "dots", beat > 3.9, f"bar {n - 1} beat {beat:.2f}")
            after = [c for c in self.score.cues if c.at > before.at][0]
            self.assertAlmostEqual(after.at, song.bar(n, 1), delta=.001)

    def test_the_lists_play_the_drums(self):
        """From any beat of the bar: a white look on every snare, a red one on every kick, and nothing further than 50 ms out."""
        kick, snare, hat = (lambda i, c=c: motion.spec(motion.RING, "arcs", color=c) for c in (song.R, song.W, song.B))
        for first, beats in ((0, 4), (1, 3)):
            for beat, s in steps(song.groove(kick, snare, hat, first, beats)):
                near = round(2 * beat) / 2
                self.assertLess(abs(beat - near) * song.BEAT, .051)
                want = song.W if first + near in song.SNARES else song.R if first + near in song.KICKS else song.B
                self.assertEqual(s.channels["color"], want, f"beat {first + near}")

    def test_a_step_a_pluck(self):
        for c in self.looks("list:plucks") + self.looks("list:haze_"):
            at = (c.at - song.BAR0) / song.BEAT % 32
            tune = [b + 16 * turn for turn in (0, 1) for b in song.PLUCKS[turn]]
            for beat, _ in steps(c.scenes)[1:]:
                self.assertLess(min(abs(at + beat - b) for b in tune) * song.BEAT, .06, c.label)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_projector_limits(self):
        for b in self.every[1:]:
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.every:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.every):
            self.assertLess(late, .55, label)

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score()
        self.assertGreater(len(seen), 60)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        self.assertFalse([c.label for c in self.every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")])

    def test_words_never_turn_over(self):
        lettered = [c for c in self.every if getattr(c, "text", None)]
        self.assertGreaterEqual(len(lettered), 9)
        for c in lettered:
            self.assertFalse(any(c.cnf[6:9]), c.label)

    def test_three_colours_but_for_the_peak(self):
        peak = [c for c in self.every if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001]
        for c in self.every:
            if c in peak:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif show.is_program(c) and getattr(c, "scenes", None) and not getattr(c, "look", "").startswith("prog:"):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.group != "dots"} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in peak if c.kind == show.FRAME and len(colours(c)) >= 5]), 4)

    def test_no_drums_no_pictures(self):
        """Bars 96-111 are beams in the air and nothing else."""
        self.assertFalse(self.looks("icon:", 95, 112) + self.looks("logo:", 95, 112) + self.looks("title:", 95, 112) + self.looks("prog:", 95, 112))
        self.assertGreaterEqual(len(self.looks("haze:", 95, 112) + self.looks("list:haze_", 95, 112)), 9)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 12)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 5)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 16), f"the drop at bar {n} has its haze sweep")
        self.assertEqual({c.look for c in self.looks("icon:")}, {f"icon:{name}" for name in song.MINE}, "every picture drawn is used")

    def test_a_change_every_other_bar_at_the_least_in_the_drops(self):
        for first, last in ((32, 63), (64, 95), (112, 143)):
            at = [c.at for c in self.every if song.bar(first) - .001 <= c.at <= song.bar(last) + .001]
            self.assertLessEqual(max(b - a for a, b in zip(at, at[1:])), 2 * song.BAR + .01)

    def test_the_falling_voice_brings_the_manta_or_the_dive(self):
        """Bar 3 of every eight, wherever the voice is singing."""
        falls = self.bars_of("icon:manta_glide") + self.bars_of("list:the_dive")
        for n in (19, 27, 35, 43, 51, 59, 83, 91, 115, 123, 131, 139):
            self.assertIn(n, falls)

    def test_the_title_stands_on_the_held_notes(self):
        titles = self.looks("title:")
        self.assertEqual([c.look for c in titles], [f"title:{k}" for k in range(8)], "never printed the same way twice")
        self.assertTrue(all(c.text == song.WORD for c in titles))
        for c in titles[:4] + titles[4:5] + titles[6:7]:
            self.assertIn(round((c.at - song.BAR0) / song.BAR, 2) % 8, (2, 6), c.label)

    def test_the_coral_opens_a_little_more_each_time(self):
        seen = [(c.at, len(c.points)) for c in self.looks("icon:opening_coral", -1, song.CALM)]
        self.assertEqual([round((t - song.BAR0) / song.BAR) for t, _ in seen], [14, 33, 81, 117])
        self.assertEqual([n for _, n in seen], sorted(n for _, n in seen))

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_it_builds_the_same_with_any_page_or_none(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("")], [(c.at, c.label) for c in song.cues("[Hook]\nqxz zkq")])

    def test_credits_and_the_dark_at_the_end(self):
        self.assertIn(song.MAKER, [getattr(c, "text", None) for c in self.score.cues])
        self.assertEqual(self.every[-1].kind, show.BLACKOUT)
        self.assertLess(self.every[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
