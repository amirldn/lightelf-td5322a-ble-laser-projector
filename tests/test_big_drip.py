"""Big Drip: the grid, the drops out of the dark, the voice, the colour plan, the motif and what may be sent."""

import hashlib
import json
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import audio, icons, settings
from shows.tracks import big_drip as song

ROOT = Path(__file__).resolve().parents[1]
WORDS = {song.TITLE.upper(), song.ARTIST.upper()}


class BigDrip(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.built, cls.plain = song.cues(), song.cues("")

    def at(self, n):
        return next(c for c in self.built if abs(c.at - song.bar(n)) < .002)

    def before(self, cue, back=1):
        return self.built[self.built.index(cue) - back]

    # --- the song ---

    def test_it_is_the_playlist_row(self):
        row = next(r for r in json.loads((ROOT / "tasks/playlist-shows/songs.json").read_text()) if r[0] == "big-drip") \
            if (ROOT / "tasks/playlist-shows/songs.json").is_file() else None
        if row is None:
            self.skipTest("the playlist is private")
        self.assertEqual((song.TITLE, song.ARTIST), (row[1], row[2]))
        self.assertAlmostEqual(song.DURATION, row[3], delta=1.5)
        self.assertEqual(song.AUDIO, "music/big-drip.mp3")

    def test_the_grid(self):
        self.assertEqual((song.BPM, song.BAR0), (140.0, .105))
        for n, t in [(18, 30.962), (26, 44.676), (40, 68.676), (50, 85.819), (66, 113.248), (74, 126.962), (82, 140.676)]:
            self.assertAlmostEqual(song.bar(n), t, delta=.001)
        self.assertAlmostEqual(song.ENCORE * song.BAR, 96.0, places=6)

    def test_the_808_comes_in_on_the_drop_bars(self):
        path = audio.find(song.AUDIO)
        try:
            import librosa
            import scipy.signal as signal
        except ImportError:
            self.skipTest("librosa is only for analysis")
        if path is None or not Path(path).is_file():
            self.skipTest("the song is private")
        y, sr = librosa.load(path, sr=11025)
        self.assertAlmostEqual(len(y) / sr, song.DURATION, delta=.05)
        low = signal.sosfiltfilt(signal.butter(4, [30, 120], "band", fs=sr, output="sos"), y)
        loud = lambda a, b: (low[int(a * sr):int(b * sr)] ** 2).mean() ** .5
        for n in song.DROPS + song.SLAMS:
            t = song.bar(n)
            self.assertGreater(loud(t + .05, t + .25), 8 * loud(t - .25, t - .05), n)

    # --- the page ---

    def test_a_strange_page_changes_nothing(self):
        noise = "\n".join("zkq zxq qxz qzx" for _ in range(75))
        self.assertEqual([c.commands for c in song.cues(noise)], [c.commands for c in self.plain])
        self.assertEqual({t for c in self.plain if (t := getattr(c, "text", None) or getattr(c, "words", None))}, WORDS)

    def test_the_page_only_lends_five_checked_words(self):
        self.assertEqual([c.label for c in self.built], [c.label for c in self.plain])
        self.assertEqual([c.at for c in self.built], [c.at for c in self.plain])
        rows, notes = song.slots()
        if not song.lyrics_source():
            self.skipTest("the page is private")
        self.assertEqual(notes, [])
        self.assertEqual(len(rows), 75)
        shown = {}
        for name in (n for n, (_, t) in song.SUNG.items() if t in song.VOCALS):
            word = song.token(rows, name)
            self.assertTrue(word, name)
            cue = next(c for c in self.built if getattr(c, "moment", None) == name)
            self.assertTrue(cue.text == word, name)
            self.assertTrue(cue.cnf[11] and not any(cue.cnf[5:11]), f"{name}: a word must not spin")
            shown[name] = word
        self.assertEqual(len({t for c in self.built if (t := getattr(c, "text", None)) and t not in WORDS}), len(shown))
        labels = " ".join(c.label for c in self.built).upper()
        source = Path(song.__file__).read_text().upper()
        for name, word in shown.items():
            self.assertFalse(bool(re.search(rf"\b{word}\b", labels)), name)       # bool: a failure must not print it
            self.assertFalse(bool(re.search(rf"[\"']{word}[\"']", source)), name)
            self.assertEqual(hashlib.sha256(word.lower().encode()).hexdigest()[:12], song.VOCALS[song.SUNG[name][1]][2])

    def test_every_picture_is_whole_on_its_moment(self):
        used = [(c.moment, c) for c in self.built if getattr(c, "moment", None)]
        self.assertEqual({name for name, _ in used}, set(song.SUNG))
        for name, cue in used:
            t = song.SUNG[name][1]
            self.assertLess(min(abs(cue.at - t), abs(cue.at - t - 96)), .01, name)
        for name, (row, t) in song.SUNG.items():            # and inside the line it belongs to
            self.assertGreaterEqual(t, song.LINES[row - 1] - .01, name)
            self.assertLess(t, song.LINES[row] + .5 if row < len(song.LINES) else song.DURATION, name)

    # --- the design ---

    def test_every_drop_comes_out_of_the_dark(self):
        for n in song.DROPS:
            cue, dark = self.at(n), self.before(self.at(n))
            self.assertTrue(show.is_program(cue), n)
            self.assertEqual(dark.kind, show.BLACKOUT, n)
            self.assertTrue(.7 <= cue.at - dark.at <= 1.15, n)
        for n in song.SLAMS:
            cue = self.at(n)
            lead = next(i for i, p in enumerate(cue.points) if p[2])
            self.assertGreaterEqual(lead / 125, .3)

    def test_the_splash_grows_at_every_drop(self):
        sizes = [c.crown for c in self.built if getattr(c, "crown", None)]
        self.assertEqual(sizes, [3, 5, 7, 9, 13])
        self.assertEqual(sorted(song.crown_prongs), [n for n in song.DROPS if n != 82])

    def test_the_ice_cracks_further_each_time(self):
        self.assertEqual([c.crack for c in self.built if hasattr(c, "crack")], [0, 1, 2, 3])

    def test_cold_colours_only_until_the_prism(self):
        names = {v: k for k, v in art.COLORS.items()}
        for c in self.built:
            prism = song.bar(song.PEAK) - .01 <= c.at < song.bar(song.PEAK_END) - .3
            if c.kind == show.FRAME:
                colours = {names[p[2]] for p in c.points if p[2]}
                if not prism:
                    self.assertLessEqual(colours, song.COLD, c.label)
                    self.assertLessEqual(len(colours), 3, c.label)
            elif show.is_program(c) and not prism:
                self.assertLessEqual({sc.channels.get("color", 0) for sc in c.program_scenes}, {song.WHITE, song.BLUE, song.VIOLET}, c.label)
                self.assertFalse(any(sc.channels.get("flow", 0) >= 128 for sc in c.program_scenes), c.label)
        self.assertGreaterEqual(len({p[2] for p in self.at(74.78).points if p[2]}), 6)

    def test_haze_leads_the_first_eight_bars(self):
        first = [c for c in self.built if c.at < song.bar(8) - .01]
        self.assertGreaterEqual(len(first), 8)
        self.assertTrue(all(c.look.startswith("haze:") for c in first))
        self.assertEqual(len({c.look for c in first}), len(first))
        for n in song.HAZE_DROPS:
            self.assertTrue(any(getattr(c, "look", "").startswith("haze:") for c in self.built if song.bar(n) < c.at < song.bar(n + 4)), n)

    def test_variety(self):
        looks = [c.look for c in self.built if hasattr(c, "look")]
        logos = [x for x in looks if x.startswith("logo:")]
        self.assertGreaterEqual(len(set(logos)), 4)
        self.assertEqual(len(logos), len(set(logos)))
        builtins = [c for c in self.built if getattr(c, "look", "").startswith("prog:")]
        self.assertGreaterEqual(len({c.look for c in builtins}), 2)
        for c in builtins:
            following = self.built[self.built.index(c) + 1]
            self.assertTrue(1.99 * song.BAR <= following.at - c.at <= 4 * song.BAR, c.look)
        lists = {c.label for c in self.built if show.is_program(c)} | {x for x in looks if x.startswith(("haze:", "geo:"))}
        self.assertGreaterEqual(len(lists), 16)
        titles = [c for c in self.built if getattr(c, "words", None) == song.TITLE.upper()]
        self.assertEqual(len({str(c.points) for c in titles}), 3)

    def test_something_changes_every_bar_in_the_drops(self):
        for n in song.DROPS:
            times = [c.at for c in self.built if song.bar(n) - .01 <= c.at <= song.bar(n + 4)]
            self.assertLessEqual(max(b - a for a, b in zip(times, times[1:])), 1.1 * song.BAR, n)

    def test_credits_then_dark(self):
        credit = next(c for c in self.built if getattr(c, "words", None) == song.ARTIST.upper())
        title = [c for c in self.built if getattr(c, "words", None) == song.TITLE.upper()][-1]
        self.assertGreaterEqual(title.at - credit.at, 2.4)
        self.assertGreater(title.at, credit.at)
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)
        self.assertLess(self.built[-1].at, song.DURATION)

    # --- what the projector can take ---

    def test_limits(self):
        for lyrics, cues in ((None, self.built), ("", self.plain)):
            self.assertEqual(song.score(lyrics).missed, [])
            self.assertGreaterEqual(cues[0].send_start, 0)
            self.assertGreaterEqual(len(cues), 120)
            for c in cues[1:]:
                self.assertGreaterEqual(c.slack, .1, c.label)
            for c in cues:
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 160, c.label)
                    self.assertLessEqual(art.frame_bounds(c.points), 340, c.label)
                    self.assertEqual(c.cnf[5], 0, c.label)               # no size pulse anywhere
                    self.assertTrue(any(c.cnf[6:]), c.label)            # and nothing stands still
                elif show.is_program(c):
                    self.assertLessEqual(len(c.program_scenes), 20)

    def test_it_builds_without_private_artwork(self):
        with patch.object(settings, "LOGO_DIR", Path("absent-artwork")):
            public = song.cues("")
        self.assertEqual(len(public), len(self.built))
        self.assertGreaterEqual(min(c.slack for c in public[1:]), .1)

    def test_its_pictures_are_in_the_shared_kit(self):
        for name, icon in song.MINE.items():
            self.assertEqual(icons.ICONS[name].steps, icon.steps)
            for k in range(icon.steps):
                self.assertLessEqual(icons.cost(name, k), 70, name)
        for name, (_, steps) in song.DRAWN.items():
            for k in range(steps):
                self.assertLessEqual(art.frame_bounds(song.P(name, k, size=300)), 340, f"{name} {k}")


if __name__ == "__main__":
    unittest.main()
