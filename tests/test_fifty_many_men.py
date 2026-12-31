"""Many Men: the grid, the drum bar and its hole, the drops, the sea climbing the tower, the four of everything, the words, the projector's limits."""
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import fifty_many_men as song
from tests.test_list_opening import late_openings

# A made-up page of the right length.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


def steps(scenes):
    """(beat it starts on, scene) for every step of a list, in the order it is seen: a list opens on its second scene."""
    t, out = 0.0, []
    for s in scenes[1:] + scenes[:1]:
        out.append((t / song.BEAT, s))
        t += s.seconds
    return out


class ManyMen(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain, "made-up page": song.cues(PAGE)}
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .2 <= c.at < song.bar(end) - .2]

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("Many Men (Wish Death)", "50 Cent", "music/fifty-many-men.mp3"))
        self.assertAlmostEqual(song.DURATION, 256.24, delta=.01)
        for n, t in [(0, .427), (6, 18.281), (14, 42.087), (30, 89.698), (50, 149.212), (70, 208.726), (78, 232.531)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.004)

    def test_every_drop_comes_out_of_the_dark(self):
        for every in self.shows.values():
            for n in song.DROPS:
                lead = song.EARLY * song.BEAT if n in song.SUNG_DROPS else 0
                hit = next(c for c in every if abs(c.at - (song.bar(n) - lead)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertEqual(dark.kind, show.BLACKOUT, n)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001, n)
                self.assertEqual(show.is_program(hit), n not in song.SUNG_DROPS, "the title where it is sung, else a list")

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])
        self.assertEqual(song.score().missed, [])

    def test_projector_limits(self):
        for name, every in self.shows.items():
            for b in every[1:]:
                self.assertGreaterEqual(b.slack, .1, f"{name}: {song.where(b.at)} {b.label}")
            for c in every:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
            for label, late in late_openings(every):
                self.assertLess(late, .55, f"{name}: {label}")

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 100)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drums_and_go_dark_in_the_hole(self):
        """Every step starts on a measured hit, the snare look is up on beats 1 and 3, and only the hole is dark."""
        lists = self.looks("list:")
        self.assertGreater(len(lists), 15)
        for c in [c for c in lists if not song.PEAK <= (c.at - song.BAR0) / song.BAR < song.CALM]:         # in the peak every step is cut in two
            start = (c.at - song.BAR0) / song.BEAT % 4
            for beat, s in steps(c.scenes)[1:]:
                on = (start + beat) % 4
                self.assertLess(min(min(abs(on - h), 4 - abs(on - h)) for h in (*song.KICKS, *song.CLAPS, song.HOLE)), .09, c.label)
                self.assertEqual(s.group == "dots", abs(on - song.HOLE) < .09, c.label)
            self.assertAlmostEqual(sum(s.seconds for s in c.scenes), song.BAR, delta=.06)

    def test_the_lamp_holds_where_the_bass_does(self):
        held = self.looks("steady")
        self.assertEqual([int((c.at - song.BAR0) / song.BAR) for c in held], list(song.STEADY))
        for c in held:
            self.assertNotIn("dots", {s.group for s in c.scenes})

    def test_the_sea_climbs_the_tower_on_the_same_line_of_every_refrain(self):
        towers = [c for c in self.looks("icon:storm_tower", 14, 72)]
        at = [divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4) for c in towers]
        self.assertEqual([round(beat, 1) for _, beat in at], [2.6] * 5 if len(at) == 5 else [2.6] * 4)
        self.assertEqual([int(n) for n, _ in at], [15, 31, 57, 71])
        shown = []
        with patch.object(song.icons, "icon", lambda name, k=0, *a, _real=icons.icon, **how: shown.append((name, k)) or _real(name, k, *a, **how)):
            song.score("")
        self.assertEqual([k for name, k in shown if name == "storm_tower"], [0, 1, 2, 3, 4, 5, 0])

    def test_four_of_them_in_every_refrain(self):
        sung = self.looks("many:")
        self.assertEqual([c.look for c in sung], ["many:0", "many:1", "many:1", "many:2", "many:2", "many:3", "many:3"])
        for c in sung:
            self.assertAlmostEqual(c.at, song.bar(*song.ONSETS[c.line]), delta=.001)
            for word in song.MANY:
                self.assertLess(min(abs(beat - word * (1.16 if c is sung[0] else 1)) for beat, _ in steps(c.scenes)), .1)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes if s.group != "dots"} - {None}), 3, c.label)
        self.assertGreater(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 5)

    def test_refrain_three_is_beams_but_for_the_title_and_the_tower(self):
        self.assertEqual([c.look for c in self.looks("icon:", 50, 58)], ["icon:storm_tower"])
        self.assertFalse(self.looks("logo:", 50, 58))
        self.assertEqual(len(self.looks("title:", 50, 58)), 1)
        self.assertGreaterEqual(len(self.looks("haze:", 50, 58)), 10)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 10)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 5)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_title_is_never_printed_the_same_way_twice(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 8)
        self.assertEqual(len({c.look for c in titles}), 8)
        for c in titles:
            self.assertEqual(c.text, song.WORD, "the first half of the title only")

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 90)
        self.assertGreater(len({c.line for c in near}), 75)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-1.1 <= late <= 4.2, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, every in self.shows.items():
            lettered = [c for c in every if getattr(c, "text", None)]
            self.assertEqual({c.text for c in lettered}, {song.WORD, song.MAKER, "ABC", "2027"})
            for cue in lettered:
                self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_projector_shapes_that_can_be_misread(self):
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), {("arcs", motion.STAR_RING), ("lines", motion.PINWHEEL), ("lines", motion.STAR5), ("lines", motion.SHARDS), ("lines", motion.BLADES), ("lines", motion.CROSS)}, c.label)

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        name = words(song.TITLE)
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)} - {tuple(name[:4])}              # the title may be named
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_the_page_changes_nothing_on_the_wall(self):
        plain = [(c.at, c.label) for c in self.plain]
        for page in (PAGE, "one line\nand another"):
            self.assertEqual([(c.at, c.label) for c in song.cues(page)], plain)
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True))
        self.assertTrue(song.slots("one line\nand another")[1])

    def test_credits_and_the_dark_at_the_end(self):
        self.assertIn(song.MAKER, " | ".join(c.label for c in self.plain))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
