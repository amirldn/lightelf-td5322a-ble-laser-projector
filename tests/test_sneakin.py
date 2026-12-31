"""The Sneakin’ show (shows/tracks/sneakin.py): it must fit the projector, stay on the grid measured on the song, open every drop
out of the dark, grow its web of tripwires, keep the rainbow for the last hook, put a picture on every sung line with or without the
page, never turn a word over, never fold a travelling picture at the edge, and end dark. The placeholder page is not the song's."""

import hashlib
import re
import unittest
from pathlib import Path
from unittest import mock

from lightelf import art, show
from shows import motion
from shows.tracks import sneakin as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()
PAGE = "\n".join(" ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(9)) for n in range(len(song.LINE_STARTS)))
PLANTED = {key: (line, pos, hashlib.sha256(re.findall("[a-z]+", PAGE.splitlines()[line - 1])[pos % 9].encode()).hexdigest()[:12])
           for key, (line, pos, _) in ((k, (v[0], v[1] % 9, v[2])) for k, v in song.VOCALS.items())}
OURS = song.cues("")
with mock.patch.dict(song.VOCALS, PLANTED):
    SUNG = song.cues(PAGE)
BOTH = (OURS, SUNG)
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT


def colours(cue):
    return {p[2] for p in cue.points if p[2]}


def spinning(cue):
    return [i for i in (6, 7, 8, 9, 10) if cue.cnf and cue.cnf[i]]


class Fits(unittest.TestCase):
    def test_the_contract(self):
        self.assertEqual((song.TITLE, song.ARTIST), ("Sneakin\u2019", "Drake, 21 Savage"))
        self.assertEqual(song.AUDIO, "music/sneakin.mp3")
        self.assertAlmostEqual(song.DURATION, 251.333, places=2)
        for name in ("BPM", "BAR0", "BAR", "SECTIONS", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)

    def test_every_send_fits(self):
        for cues in BOTH:
            self.assertGreater(len(cues), 180)
            for cue in cues[1:]:
                self.assertGreaterEqual(cue.slack, .1 - 1e-6, cue.label)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)

    def test_nothing_was_left_out(self):
        self.assertEqual(song.score("").missed, [])
        with mock.patch.dict(song.VOCALS, PLANTED):
            self.assertEqual(song.score(PAGE).missed, [])

    def test_no_size_pulse_on_a_short_frame(self):
        for cues in BOTH:
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.FRAME and a.cnf and b.at - a.at < 1.5 * BAR:
                    self.assertEqual(a.cnf[5], 0, a.label)

    def test_a_built_in_graphic_is_left_alone_and_so_is_the_drawing_after_it(self):
        for cues in BOTH:
            for name in song.BUILTINS.values():
                i = next(i for i, c in enumerate(cues) if c.label.endswith(name))
                self.assertGreaterEqual(cues[i + 2].at - cues[i + 1].at, 1.0, name)


class Grid(unittest.TestCase):
    def test_the_grid_measured_on_the_song(self):
        self.assertEqual(song.BPM, 85.0)
        for n, seconds in ((8, 22.625), (36, 101.684), (56, 158.155), (60, 169.449), (76, 214.625), (88, 248.508)):
            self.assertAlmostEqual(bar(n), seconds, places=2)

    def test_the_drums_are_cut_on_the_songs_kicks_and_snares(self):
        for cue in OURS:
            if not getattr(cue, "kit", False):
                continue
            start, edges, t = (cue.at - song.BAR0) / BEAT * 4, [], 0
            for scene in cue.scenes[1:]:                 # the list opens on its second scene
                edges.append(start + t / (BEAT / 4))
                t += scene.seconds
            for e in edges[1:]:
                near = min((abs(e % 16 - s) for s in (*song.KICKS, *song.SNARES)))
                self.assertLess(near * BEAT / 4, .13, cue.label)       # a tenth of a second is the list's own step


class Drops(unittest.TestCase):
    def test_every_drop_is_a_whole_graphic_out_of_the_dark(self):
        for cues in BOTH:
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < .005)
                self.assertEqual(cues[i - 1].kind, show.BLACKOUT, n)
                self.assertGreaterEqual(cues[i].at - cues[i - 1].at, 1.0, n)
                self.assertTrue(show.is_program(cues[i]), n)

    def test_the_song_stops_and_so_does_the_light(self):
        for cues in BOTH:
            self.assertFalse([c for c in cues if bar(59, 2.45) < c.at < bar(60) - .01])

    def test_the_web_gains_wires_every_time(self):
        for cues in BOTH:
            wires = [c.web for c in cues if getattr(c, "web", None)]
            self.assertEqual(wires, sorted(set(wires)))
            self.assertEqual(wires, [3, 5, 7, 9, 12])

    def test_the_rainbow_is_only_the_last_hook(self):
        first, last = bar(song.PEAK) - .01, bar(song.PEAK_END) - .01
        flowing = lambda c: any(s.channels.get("flow", 0) for s in c.scenes)
        for cues in BOTH:
            for c in cues:
                if not first <= c.at < last:
                    if c.kind == show.FRAME:
                        self.assertLessEqual(len(colours(c)), 3, c.label)
                    if show.is_program(c):
                        self.assertFalse(flowing(c), c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 5 for c in cues if c.kind == show.FRAME and first <= c.at < last), 6)
            self.assertGreaterEqual(sum(flowing(c) for c in cues if show.is_program(c)), 3)


class Looks(unittest.TestCase):
    def test_enough_of_everything(self):
        for cues in BOTH:
            names = {c.look for c in cues if getattr(c, "look", None)}
            self.assertGreaterEqual(len({n for n in names if n.startswith("logo:")}), 4)
            self.assertGreaterEqual(len({n for n in names if n.startswith("prog:")}), 2)
            self.assertGreaterEqual(len({n for n in names if n.split(":")[0] in ("haze", "reel", "geo", "beam")}), 8)

    def test_the_first_eight_bars_are_beams_only(self):
        for cues in BOTH:
            for c in cues:
                if 0 < c.at < bar(7, 2.4):
                    self.assertTrue(re.match("haze|reel:|the wail", c.label), c.label)

    def test_everything_moves_and_nothing_outstays_two_bars(self):
        for cues in BOTH:
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.FRAME:
                    self.assertTrue(any(a.cnf[6:12]), a.label)
                if show.is_program(a) and getattr(a, "look", None) not in song.BUILTINS.values():
                    self.assertTrue(motion.moves(a.scenes), a.label)
                if a.kind != show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 2 * BAR + .01, a.label)

    def test_a_travelling_picture_leaves_before_it_folds(self):
        """The scroll bends a frame back at the edge, about 400 out; 84 units a second at 128, about 1060 at 255."""
        for cues in BOTH:
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.FRAME and a.cnf[9] and not getattr(a, "look", None):
                    pace = 140 * (.6 + 7 * (a.cnf[9] - 128) / 127)
                    self.assertLessEqual(max(p[0] for p in a.points) + pace * (b.at - a.at), 401, a.label)


class Sung(unittest.TestCase):
    def test_every_line_has_a_picture_while_it_is_sung(self):
        lines = [bar(n, beat) for n, beat in song.LINE_STARTS]
        self.assertEqual(len(lines), 77)
        self.assertEqual(lines, sorted(lines))
        for cues in BOTH:
            own = [c for c in cues if c.kind == show.FRAME and not getattr(c, "look", None) or getattr(c, "look", "")[:5] == "prog:"]
            for i, start in enumerate(lines):
                end = lines[i + 1] if i + 1 < len(lines) else start + BAR
                up = [c for c in own if start - .05 <= c.at <= end + BEAT or
                      c.at < start and cues[cues.index(c) + 1].at > start + 2 * BEAT]
                self.assertTrue(up, f"line {i + 1}")

    def test_words_come_from_the_page_and_only_when_they_match(self):
        own = {song.SIGN, "DRAKE 21 SAVAGE"}
        self.assertEqual({c.text for c in OURS if getattr(c, "text", None)}, own)
        self.assertEqual({c.text for c in song.cues(PAGE) if getattr(c, "text", None)}, own)       # another page: no word at all
        words = [c.text for c in SUNG if getattr(c, "text", None) and c.text not in own]
        self.assertGreaterEqual(len(words), 5)
        self.assertTrue(all(w.lower() in NATO for w in words))

    def test_words_never_turn_over(self):
        for cues in (*BOTH, song.cues()):
            for c in cues:
                if getattr(c, "text", None):
                    self.assertEqual(spinning(c), [], c.label)
                    self.assertTrue(110 <= c.cnf[11] <= 130, c.label)

    def test_the_page_stays_out_of_the_labels_and_the_report(self):
        text = " ".join(c.label for c in SUNG).lower() + song.slot_report(PAGE).lower()
        for word in NATO:
            self.assertNotRegex(text, rf"\b{word}\b")

    def test_no_line_of_the_real_page_is_in_the_module(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        self.assertEqual(song.slots()[1], [])
        clean = lambda s: " ".join(re.findall("[a-z0-9]+", s.lower().replace("'", "").replace("’", "")))
        module = clean(Path(song.__file__).read_text())
        for i, line in enumerate(song.lyrics_source().splitlines()[1:]):
            words = clean(line).split()
            for k in range(len(words) - 2):
                self.assertFalse(" ".join(words[k:k + 3]) in module, f"page line {i + 1}")


class Ends(unittest.TestCase):
    def test_credits_then_the_title_then_dark(self):
        for cues in BOTH:
            credit, title, dark = cues[-3:]
            self.assertEqual(credit.text, "DRAKE 21 SAVAGE")
            self.assertEqual(title.text, song.SIGN)
            self.assertGreaterEqual(title.send_start - credit.at, 1.4 * BAR)
            self.assertEqual(dark.kind, show.BLACKOUT)
            self.assertLess(dark.at, song.DURATION)


if __name__ == "__main__":
    unittest.main()
