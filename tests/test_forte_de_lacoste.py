"""Forte Forte de Lacoste: the grid, the drops, the drum the lists play, the bites and the letter on their beats, the words, the projector's limits."""
import hashlib
import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import forte_de_lacoste as song
from tests.test_list_opening import late_openings

# A made-up page of the right length, and digests made up to match it.
PAGE = "\n".join([f"{song.ARTIST} - {song.TITLE}", *["zkq qxz vwq qzx"] * len(song.ONSETS)])
NONSENSE = ("zkq", "qxz", "qzx", "vwq")
MADE_UP = {line: (1, hashlib.sha256(b"qxz").hexdigest()[:12]) for line in song.WORDS}
ROWS = Path(__file__).resolve().parents[1] / "tasks" / "playlist-shows" / "songs-2.json"


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


def beat_of(at):
    """(bar, beat) of a time in the song."""
    n, beat = divmod((at - song.BAR0) / song.BEAT + 1e-6, 4)
    return int(n), beat


class ForteDeLacoste(unittest.TestCase):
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

    def looks(self, prefix, first=-1, end=99):
        return [c for c in self.score.cues if (getattr(c, "look", "") or "").startswith(prefix) and song.bar(first) - .001 <= c.at < song.bar(end) - .001]

    def test_song_and_grid(self):
        self.assertEqual(song.AUDIO, "music/forte-de-lacoste.mp3")
        self.assertAlmostEqual(song.DURATION, 182.769, delta=.01)
        for n, t in [(0, .008), (16, 29.546), (36, 66.469), (50, 92.316), (70, 129.239), (82, 151.392), (90, 166.162)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.003)

    def test_title_and_artist_are_the_row_s(self):
        if not ROWS.is_file():
            self.skipTest("no playlist rows")
        row = next(r for r in json.loads(ROWS.read_text()) if r[0] == "forte-de-lacoste")
        self.assertEqual((song.TITLE, song.ARTIST), (row[1], row[2]))
        self.assertAlmostEqual(song.DURATION, row[3], delta=.01)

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

    def test_no_size_pulse(self):
        real, seen = show.frame, []
        with patch.object(show, "frame", lambda at, what, points, motion_=None, **k: seen.append(motion_ or {}) or real(at, what, points, motion_, **k)):
            song.score("")
        self.assertGreater(len(seen), 80)
        self.assertFalse([mo for mo in seen if mo.get(5)])

    def test_only_sheets_of_light_scroll(self):
        """A scrolling picture tears where it wraps; the haze looks are bare lines, and meant to sweep."""
        for name, every in self.shows.items():
            self.assertFalse([c.label for c in every if c.cnf and any(c.cnf[9:11]) and not c.label.startswith("Haze")], name)

    def test_the_lists_play_the_drum(self):
        """Every list from LISTS comes in on a measured hit; within a bar, a white step is up exactly on the three cracks."""
        hits = (*song.BASS, *song.SNAPS)
        placed = self.looks("list:", 16, 90)
        self.assertGreater(len(placed), 20)
        for c in placed:
            self.assertLess(min(abs(beat_of(c.at)[1] - h) for h in hits), .01, c.label)
        scenes = song.groove(lambda i: motion.spec(motion.RING, color=song.MG), lambda i: motion.spec(motion.STAR8, color=song.W), 0, 4)
        t, white = 0.0, []
        for s in scenes[1:] + scenes[:1]:
            if s.channels["color"] == song.W and not s.channels.get("size"):
                white.append(t / song.BEAT)
            t += s.seconds
        self.assertAlmostEqual(t, song.BAR, delta=.06)
        self.assertEqual(len(white), 3)
        for got, want in zip(white, song.SNAPS):
            self.assertAlmostEqual(got, want, delta=.12)

    def test_no_list_runs_past_its_own_length(self):
        """A list shorter than the time it is up starts again out of step with the drum."""
        for a, b in zip(self.plain, self.plain[1:]):
            scenes = getattr(a, "scenes", None)
            if scenes and len(scenes) > 1:
                self.assertLess(b.at - a.at, sum(s.seconds for s in scenes) + .13, f"{song.where(a.at)} {a.label}")

    def test_the_bites_and_the_letter_land_on_their_beats(self):
        for n in song.BITES:
            cue = next(c for c in self.plain if abs(c.at - song.bar(n)) < .001)
            self.assertTrue(cue.label.startswith("SNAP"), cue.label)
        letters = self.looks("letter:", 44, 48)
        self.assertEqual([round((c.at - song.BAR0) / song.BEAT) for c in letters], [4 * n + b for n, b in song.LETTERS])
        self.assertEqual(len({c.look for c in letters}), 7, "seven letters, seven ways")

    def test_the_haze_section_is_beams(self):
        self.assertFalse(self.looks("icon:", 8, 16) + self.looks("logo:", 8, 16) + self.looks("title:", 8, 16))
        self.assertGreaterEqual(len(self.looks("haze:", 8, 16)), 7)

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

    def test_enough_different_looks(self):
        self.assertGreaterEqual(len({c.look for c in self.looks("list:")}), 8)
        self.assertGreaterEqual(len({c.look for c in self.looks("logo:")}), 4)
        self.assertEqual({c.look for c in self.looks("prog:")}, {name for name, _ in song.BUILTINS.values()})
        self.assertGreaterEqual(len(song.BUILTINS), 2)
        self.assertTrue(song.HAZE_DROPS)
        for n in song.HAZE_DROPS:
            self.assertTrue(self.looks("haze:", n, n + 8), f"the drop at bar {n} has its haze sweep")

    def test_no_look_twice_running(self):
        real = [c for c in self.score.cues if getattr(c, "look", "")]
        for a, b in zip(real, real[1:]):
            self.assertNotEqual((a.look, a.label), (b.look, b.label))

    def test_pictures_come_with_their_lines(self):
        near = [c for c in self.score.cues if getattr(c, "line", None) is not None]
        self.assertGreater(len(near), 60)
        for c in near:
            late = (c.at - song.bar(*song.ONSETS[c.line])) / song.BEAT
            self.assertTrue(-2.1 <= late <= 7.5, f"{song.where(c.at)} {c.label}, line {c.line}: {late:.1f} beats")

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
        self.assertTrue([c for c in self.shows["made-up page"] if getattr(c, "text", None) == "QXZ"])
        self.assertNotIn("qxz", song.slot_report(PAGE, words=True).lower())

    def test_no_run_of_four_words_from_the_page_in_the_code(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page")
        words = lambda text: re.findall(r"[\w$']+", text.lower())                    # noqa: E731
        page = [words(line) for line in song.lyrics_source().splitlines()[1:]]
        runs = {tuple(w[i:i + 4]) for w in page for i in range(len(w) - 3)} - {tuple(words(song.TITLE)[i:i + 4]) for i in range(8)}
        for path in (song.__file__, __file__):
            with open(path) as f:
                code = words(f.read())
            self.assertEqual(sum(tuple(code[i:i + 4]) in runs for i in range(len(code))), 0, path)

    def test_a_page_of_another_length_changes_nothing(self):
        self.assertEqual([(c.at, c.label) for c in song.cues("one line\nand another")], [(c.at, c.label) for c in self.plain])

    def test_credits_and_the_dark_at_the_end(self):
        labels = " | ".join(c.label for c in self.plain)
        for name in (*song.NAMES, *song.MCS):
            self.assertIn(" ".join(name), labels)
        for c in self.looks("credit"):
            after = min(q.at for q in self.plain if q.at > c.at + .001)
            self.assertGreaterEqual(after - c.at, 1.9 * song.BAR, "two bars to read a credit")
        self.assertEqual(self.plain[-1].kind, show.BLACKOUT)
        self.assertLess(self.plain[-1].at, song.DURATION - .2)


if __name__ == "__main__":
    unittest.main()
