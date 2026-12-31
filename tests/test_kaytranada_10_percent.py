"""10%: the grid, the sung number, the drops, the drum part the lists play, the pictures on their lines, the tenth's colour, the projector's limits."""
import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import kaytranada_10_percent as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq vwq qzx qxz"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (-1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
YELLOW = art.COLORS["yellow"]


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


class TenPercent(unittest.TestCase):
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

    def test_song_and_grid(self):
        self.assertEqual((song.TITLE, song.ARTIST, song.AUDIO), ("10% (feat. Kali Uchis)", "KAYTRANADA, Kali Uchis", "music/kaytranada-10-percent.mp3"))
        self.assertAlmostEqual(song.DURATION, 186.68, delta=.01)
        for n, t in [(0, .015), (4, 8.904), (20, 44.459), (52, 115.571), (60, 133.348), (76, 168.904), (84, 186.682)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_every_drop_is_a_list_out_of_the_dark_on_the_bar_line(self):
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

    def test_no_size_pulse_and_no_scrolling_picture(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append((what, motion_ or {})) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 80)
        self.assertFalse([what for what, mo in seen if mo.get(5)])
        self.assertFalse([what for what, mo in seen if (mo.get(9) or mo.get(10)) and not what.lower().startswith("haze")])

    def test_nothing_that_can_be_misread(self):
        """No star in a ring, no five-pointed star drawn in one line, no four-blade pinwheel."""
        for c in self.score.cues:
            for s in getattr(c, "scenes", None) or []:
                self.assertNotIn((s.group, s.picture), {("arcs", motion.STAR_RING), ("lines", motion.PINWHEEL), ("lines", 36)}, c.label)

    def test_the_lists_play_the_drum_part(self):
        """From any beat a list may start on, every step starts on a measured hit and the snares fall on 1.75 and 3."""
        for start in (0.1, 0.5, 1.0):
            scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.R), lambda i: motion.spec(motion.STAR8, color=song.W), start, 4)
            t, starts = 0.0, []
            for s in scenes[1:] + scenes[:1]:
                starts.append((start + t / song.BEAT, s.channels["color"]))
                t += s.seconds
            self.assertAlmostEqual(t, 4 * song.BEAT, delta=.06)
            for beat, color in starts[1:]:
                self.assertLess(min(abs(beat % 4 - h) for h in (*song.PULSE, 4)), .1)
                self.assertEqual(color == song.W, min(abs(beat % 4 - h) for h in song.SNARES) < .1)

    def test_three_colours_but_for_the_peak(self):
        for every in self.shows.values():
            for c in every:
                if song.bar(song.PEAK) - .001 <= c.at < song.bar(song.CALM) - .001:
                    continue
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
                elif show.is_program(c) and getattr(c, "scenes", None):
                    self.assertLessEqual(len({s.channels.get("color") for s in c.scenes} - {None}), 3, c.label)
        self.assertTrue([c for c in self.plain if song.bar(song.PEAK) <= c.at < song.bar(song.CALM) and c.kind == show.FRAME and len(colours(c)) >= 5])

    def test_the_slice_is_yellow_everywhere(self):
        for palette in (song.TEAL, song.HOT, song.WHITE, song.GREEN):
            self.assertEqual(palette[2], "yellow")
        starring = [c for c in self.plain if c.kind == show.FRAME and "slice" in c.label.lower()]
        self.assertGreaterEqual(len(starring), 12)
        for c in starring:
            self.assertIn(YELLOW, colours(c), c.label)

    def test_ten_beams_and_no_pictures(self):
        self.assertFalse(self.looks("icon:", 68, 76) + self.looks("logo:", 68, 76) + self.looks("number:", 68, 76))
        self.assertGreaterEqual(len(self.looks("haze:", 68, 76)), 10)
        lit = lambda points: sum(1 for p in points if p[2])                              # noqa: E731
        for kind in ("floor", "ceiling", "posts", "spokes", "side"):
            self.assertEqual(lit(song.ten_beams(kind)), 10 * lit(song.ten_beams(kind, missing=tuple(range(1, 10)))), kind)

    def test_a_tenth_of_a_circle(self):
        tip, a, *_, b, _ = song._wedge(0, 0, 100, 45)
        self.assertAlmostEqual((a[0] * b[0] + a[1] * b[1]) / 1e4, .809, delta=.001)      # the cosine of 36 degrees

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, *_ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_no_look_twice_running(self):
        looks = [c.look for c in self.score.cues if getattr(c, "look", "").startswith("list:")]
        self.assertFalse([a for a, b in zip(looks, looks[1:]) if a == b])

    def test_the_number_lands_on_the_sung_beat(self):
        numbers = [c for c in self.looks("number:") if c.line is not None]
        self.assertEqual(len(numbers), 6)
        self.assertEqual(len({c.look for c in self.looks("number:")}), 7, "never drawn the same way twice")
        for c in numbers:
            n, beat = divmod((c.at - song.BAR0) / song.BEAT + 1e-6, 4)
            self.assertAlmostEqual(beat, song.NUMBER, delta=.01, msg=c.label)
            self.assertEqual(int(n), song.ONSETS[c.line][0])

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 60)
        for c in near:
            n, beat = song.ONSETS[c.line]
            late = (c.at - song.bar(n, beat)) / song.BEAT
            self.assertTrue(-1 <= late <= 6, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")
        scored = {c.line for c in near} | {39}                                           # 39 is the big cat's, one of the projector's own
        self.assertEqual(scored, set(range(len(song.ONSETS))), "every line has its picture")

    def test_its_own_icons_fit_the_kit(self):
        for name in song.MINE:
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(len(icons.icon(name, k)), 70, f"{name} {k}")

    def test_words_never_turn_over(self):
        """A turning sign reads backwards half the time, so anything with letters or digits only bends."""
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
        labels = " | ".join(c.label for c in self.plain)
        self.assertIn(song.MAKER, labels)
        self.assertIn(song.GUEST, labels)
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLessEqual(self.plain[-1].at, song.bar(song.END) + .001)


if __name__ == "__main__":
    unittest.main()
