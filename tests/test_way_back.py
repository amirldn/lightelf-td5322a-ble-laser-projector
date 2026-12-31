"""way back: both grids, the sung title, the drops, the drum and bass parts the lists play, the shot played backwards, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import way_back as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class WayBack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.score = song.score("")
        cls.plain = song.cues("")
        cls.shows = {"no page": cls.plain}
        with patch.object(song, "WORDS", MADE_UP):
            cls.shows["made-up page"] = song.cues(PAGE)
            cls.missed_paged = song.score(PAGE).missed
        if song.LYRICS_FILE.is_file():
            cls.shows["the real page"] = song.cues()

    def looks(self, prefix, first=-1, end=song.END):
        return [c for c in self.score.cues if getattr(c, "look", "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_both_grids(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("way back", "Travis Scott", "music/way-back.mp3"))
        self.assertAlmostEqual(song.DURATION, 272.501, delta=.01)
        self.assertAlmostEqual(song.BAR, song.bar(1) - song.bar(0), delta=1e-6, msg="the preview tool reads BAR0 and BAR")
        for n, t in [(0, .025), (16, 44.937), (32, 89.849), (44, 123.53), (60, 156.072), (100, 237.428), (116, 269.97)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.01)
            self.assertAlmostEqual(song.bar_of(song.bar(n)), n, delta=1e-6)
        self.assertAlmostEqual(song.BAR0 + 44 * 4 * 60 / song.BPM, song.BAR2, delta=.02, msg="the new song starts on the old one's bar line")

    def test_every_drop_is_a_list_out_of_the_dark_on_its_beat(self):
        for every in self.shows.values():
            for n in song.DROPS:
                hit = next(c for c in every if abs(c.at - song.bar(n)) < .001)
                dark = every[every.index(hit) - 1]
                self.assertTrue(show.is_program(hit), "a list shows whole; a drawing would trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, song.BLACKOUT - .001)

    def test_nothing_is_left_out(self):
        self.assertEqual(self.score.missed, [])
        self.assertEqual(self.missed_paged, [])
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

    def test_the_lists_play_the_drums_and_then_the_bass(self):
        """Before the switch white falls on the claps; after it, on the bass notes. Every step starts on a measured beat."""
        for n, accents, whole in ((22, song.CLAPS, song.KICKS), (61, [b - 4 for b in song.BASS if 4 <= b < 8], [i / 2 for i in range(8)])):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.V), lambda i: motion.spec(motion.STAR8, color=song.W), n, 0, 4)
            t = 0.0
            for s in scenes[1:] + scenes[:1]:
                beat = t / song.beat_at(n)
                self.assertLess(min(abs(beat - h) for h in (*accents, *whole)), .11)
                self.assertEqual(s.channels["color"] == song.W, min(abs(beat - a) for a in accents) < .11, f"bar {n} beat {beat:.2f}")
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.beat_at(n), delta=.06)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertGreaterEqual(len([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5]), 4)

    def test_the_hush_is_beams_only(self):
        self.assertFalse(self.looks("icon:", 92, 100) + self.looks("logo:", 92, 100) + self.looks("title:", 92, 100))
        self.assertGreaterEqual(len(self.looks("haze:", 92, 100)), 7)

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_the_shot_is_played_backwards(self):
        """A step at a time up to the drop at 108, then all of it, on a grid of half bars; the ball ends in the kid's arms."""
        steps = [c.label for c in self.looks("icon:unshot_ball")]
        self.assertEqual(len(steps), 5 + 6)
        last = self.looks("icon:unshot_ball", 108)
        self.assertEqual([round((c.at - song.bar(108)) / song.beat_at(108), 2) for c in last], [2, 4, 6, 8, 10, 12])
        self.assertEqual(len({str(icons.icon("unshot_ball", k)) for k in range(6)}), 6)
        self.assertGreater(self.looks("icon:ball_come_home")[0].at, last[-1].at)

    def test_the_title_lands_on_the_sung_beat(self):
        titles = self.looks("title:")
        self.assertEqual(len(titles), 12)
        self.assertEqual(len({c.look for c in titles}), 12, "never printed the same way twice")
        sung = [c for c in titles if c.line is not None]
        self.assertEqual(len(sung), len(song.SUNG))
        for c, (n, beat) in zip(sung, song.SUNG.items()):
            self.assertAlmostEqual(c.at, song.bar(n, beat), delta=.01, msg=c.label)

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 80)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.beat_at(n)
            self.assertTrue(-1 <= late <= 6, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters only bends."""
        for name, cues in self.shows.items():
            for cue in cues:
                if getattr(cue, "text", None) and cue.cnf:
                    self.assertFalse(any(cue.cnf[6:9]), f"{name}: {cue.label}")

    def test_no_words_from_the_page_in_labels(self):
        for word in NONSENSE:
            self.assertFalse([c.label for c in self.shows["made-up page"] if word in c.label.lower()])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[a-z0-9$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        self.assertIn(song.MAKER, " | ".join(c.label for c in self.plain))
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
