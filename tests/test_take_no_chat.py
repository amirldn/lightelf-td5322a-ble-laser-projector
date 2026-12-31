"""Take No Chat: the grid, the tag that shuts everything up, the drops, the motif, the headphones, the projector's limits."""
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion, songs
from shows.tracks import take_no_chat as song
from tests.test_list_opening import late_openings


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class TakeNoChat(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score()
        cls.cues = song.cues()

    def looks(self, prefix, first=-1, end=song.END + 1):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def at(self, n):
        return next(c for c in self.cues if abs(c.at - song.bar(n)) < .001)

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Take No Chat", "Bushbaby", "music/take-no-chat.mp3"))
        self.assertIs(songs.load("take-no-chat"), song)
        self.assertAlmostEqual(song.DURATION, 214.335, delta=.01)
        for n, t in [(0, 0), (20, 34.286), (36, 61.714), (84, 144.0), (100, 171.429), (125, 214.286)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
        for n in (*song.DROPS, *song.FILLS):
            hit = self.at(n)
            dark = self.cues[self.cues.index(hit) - 1]
            self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])

    def test_a_lyrics_page_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.cues])

    def test_something_lands_on_every_tag(self):
        """Every fourth bar line: a drop, the title, or a chatterbox shut up (and it was talking just before)."""
        shut = 0
        for n in song.TAGS:
            cue = next((c for c in self.score.cues if abs(c.at - song.bar(n)) < .001), None)
            self.assertIsNotNone(cue, f"bar {n}")
            self.assertRegex(cue.look, "^(drop|title|hush|eyes)", f"bar {n}")
            if cue.look.startswith("hush") and n not in (76, 112):
                before = self.score.last(cue.at)
                self.assertEqual(before.look.split(":")[1], cue.look.split(":")[1], f"bar {n}")
                self.assertLess(cue.at - before.at, 2.2 * song.BEAT)
            shut += cue.look.startswith("hush")
        self.assertGreaterEqual(shut, 14)

    def test_hushed_another_way_each_time(self):
        kinds = [c.look for c in self.looks("hush:")]
        self.assertGreaterEqual(len(set(kinds)), len(kinds) - 1, "only the first one, the zip, comes back")

    def test_the_title_is_drawn_a_new_way_each_time(self):
        titles = self.looks("title:")
        self.assertEqual([round(c.at / song.BAR) for c in titles], [8, 28, 44, 60, 72, 92, 104, 120])
        self.assertEqual(len({c.label for c in titles}), 8)

    def test_projector_limits(self):
        for b in self.cues[1:]:
            self.assertGreaterEqual(b.slack, .1, f"{song.where(b.at)} {b.label}")
        for c in self.cues:
            if c.kind == show.FRAME:
                self.assertLessEqual(len(c.points), 160, c.label)
                self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
        for label, late in late_openings(self.cues):
            self.assertLess(late, .55, label)

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score()
        self.assertGreater(len(seen), 60)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        self.assertFalse([c.label for c in self.cues if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")])

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        lettered = [c for c in self.cues if getattr(c, "text", None)]
        self.assertEqual(len(lettered), 9)
        self.assertFalse([c.label for c in lettered if any(c.cnf[6:9])])

    def test_mouths_and_the_clam_only_bend(self):
        for c in self.score.cues:
            if getattr(c, "look", "").split(":")[-1] in ("zip_mouth", "four_mouths", "shut_clam"):
                self.assertFalse(any(show.encode(c).cnf[6:9]), c.label)

    def test_no_projector_shapes_that_can_be_misread(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or ():
                self.assertFalse(s.group == "lines" and s.picture == motion.PINWHEEL, c.label)
                self.assertFalse(s.group == "arcs" and s.picture == motion.STAR_RING, c.label)

    def test_the_lists_step_on_the_drums(self):
        """From beat 3 of a bar: the snare's look is up on 3 and again on 1, and every step starts on a measured hit."""
        scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.AM), lambda i: motion.spec(motion.STAR8, color=song.W), 3, 2.4)
        t = 0.0
        for s in scenes[1:] + scenes[:1]:
            beat = (3 + t / song.BEAT) % 4
            self.assertLess(min(abs((beat - h + 2) % 4 - 2) for h in song.DRUMS), .13)
            self.assertEqual(s.channels["color"] == song.W, min(abs(beat - c) for c in song.SNARES) < .13)
            t += s.seconds
        self.assertAlmostEqual(t, 2.4 * song.BEAT, delta=.06)

    def test_three_colours_but_for_the_peak(self):
        peak = range(song.PEAK, song.CALM)
        for c in self.score.cues:
            if int(c.at / song.BAR + 1e-6) in peak:
                continue
            if c.kind == show.FRAME:
                self.assertLessEqual(len(colours(c)), 3, c.label)
            elif getattr(c, "scenes", None):
                self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.cues if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 6)

    def test_the_bush_babys_eyes_stay_amber(self):
        amber = art.COLORS["yellow"]
        for c in self.looks("icon:galago", 0, song.PEAK) + self.looks("eyes:"):
            self.assertIn(amber, colours(c), c.label)

    def test_the_eyes_change_mood_every_time(self):
        self.assertEqual([c.look for c in self.looks("eyes:")], [f"eyes:{k}" for k in (3, 4, 0, 5, 6, 2)])

    def test_the_haze_section_is_beams_but_for_the_title(self):
        self.assertFalse(self.looks("icon:", 68, 76) + self.looks("logo:", 68, 76) + self.looks("prog:", 68, 76))
        self.assertGreaterEqual(len(self.looks("haze:", 68, 76)), 8)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 12)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 5)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 16), f"the drop at bar {n} has its haze sweep")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_credit_and_the_dark_at_the_end(self):
        self.assertEqual([c.text for c in self.looks("credit")], ["BUSHBABY"])
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
