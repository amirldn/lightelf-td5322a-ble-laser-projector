"""The lite music shows (shows/lite.py): built by rule from an analysis, so the rules are what is tested.

Everything here runs on analyses and lyrics made up in this file: the songs, their lyrics and their measured
analyses are private and are not in the repo. Two optional tests at the end use real audio if it is there."""

from __future__ import annotations

import importlib.util
import tempfile
import json
import unittest
from pathlib import Path

from lightelf import art, show
from shows import library, lite, songs

ROOT = Path(__file__).resolve().parent.parent
BPM, BAR0 = 136.0, 0.4
BAR = 240 / BPM

# intro 8, build 8, drop 16, break 8, build 8, drop 16 (the biggest), outro 8
PARTS = [("intro", 8), ("build", 8), ("drop", 16), ("break", 8), ("build", 8), ("drop", 16), ("outro", 8)]
VERSE = [(8 + i, 1.0, 3.0) for i in range(6)]                    # six sung phrases, on beat 2 of bars 8-13
BRIDGE = [(32 + i, 0.5, 3.0) for i in range(4)]
# Made up for the test (no song's words): a line per sung phrase, some with a pictured word, one counted.
LYRICS = """Test song Lyrics
[Verse 1]
My heart is a drum
One two three four
We dance until the sun
Call me on the phone
Nothing left to lose
The fire in your eyes

[Drop]
Jump jump jump

[Bridge]
Running through the rain
A star above the city
Somewhere far along
Hold on to the night
"""


def analysis(**kw):
    return lite.synthetic(BPM, BAR0, PARTS, vocals=VERSE + BRIDGE, tail=2.0, **kw)


def build(lyrics=LYRICS, **kw):
    kw.setdefault("title", "Test Song")
    kw.setdefault("artist", "The Testers")
    return lite.cues(analysis(), lyrics, **kw)


def bar_of(cue):
    return (cue.at - BAR0) / BAR


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.analysis = analysis()
        cls.built = build(seed=3)

    def test_validates(self):
        self.assertEqual(lite.validate(self.built, self.analysis, ("The Testers", "Test Song")), [])

    def test_builds_for_many_seeds_palettes_and_without_lyrics(self):
        for seed in range(6):
            for lyrics in (LYRICS, None):
                palette = list(lite.PALETTES)[seed % len(lite.PALETTES)]
                with self.subTest(seed=seed, lyrics=bool(lyrics)):
                    built = build(lyrics, seed=seed, palette=palette)
                    self.assertEqual(lite.validate(built, self.analysis, ("The Testers", "Test Song")), [])

    def test_sends_in_time_and_inside_the_point_budget(self):
        show.build(list(self.built))                              # raises if any cue cannot be sent in time
        self.assertTrue(all(len(c.points) <= art.DRAW_POINT_BUDGET for c in self.built if c.points))
        self.assertEqual(self.built, sorted(self.built, key=lambda c: c.at))

    def test_same_seed_same_show(self):
        key = lambda cues: [(round(c.at, 4), c.kind, c.label, repr(c.commands[:1])) for c in cues]
        self.assertEqual(key(build(seed=3)), key(self.built))
        self.assertNotEqual(key(build(seed=4)), key(self.built))

    def test_dark_before_each_drop_then_a_look_on_the_downbeat(self):
        for d in self.analysis["drops"]:
            t = BAR0 + d["bar"] * BAR
            hit = next(c for c in self.built if abs(c.at - t) < 0.02)
            self.assertEqual(hit.role, "drop")
            self.assertNotEqual(hit.kind, show.BLACKOUT)
            dark = [c for c in self.built if c.kind == show.BLACKOUT and t - 2 < c.at < t][-1]
            self.assertFalse([c for c in self.built if dark.at < c.at < t - 0.02], "something lights up inside the dark")
            self.assertTrue(0.6 <= hit.send_start - dark.at <= 0.95, hit.send_start - dark.at)
            risers = [c for c in self.built if c.role == "riser" and t - 4.5 * BAR < c.at < t]
            self.assertTrue(risers, f"no riser into the drop at bar {d['bar']}")

    def test_rainbow_only_in_the_biggest_drop(self):
        first, end = lite.rainbow_span(self.analysis)
        self.assertEqual((first, end), (48, 64))
        rainbow = [c for c in self.built if lite.is_rainbow(c)]
        self.assertTrue(rainbow, "the biggest drop has no rainbow")
        self.assertTrue(all(first - 1e-6 <= bar_of(c) < end for c in rainbow), [c.label for c in rainbow if not first <= bar_of(c) < end])

    def test_drops_keep_changing_and_calm_parts_are_calmer(self):
        per_bar = lambda label: sum(1 for c in self.built if c.section == label) / sum(b for l, b in PARTS if l == label)
        self.assertGreaterEqual(per_bar("drop"), 1.0)
        self.assertLess(per_bar("intro"), per_bar("drop"))
        self.assertLess(per_bar("break"), per_bar("drop"))

    def test_nothing_the_projector_shows_badly(self):
        """No parts timed by waits inside a frame, and no size pulse on a frame that is soon replaced."""
        for c, nxt in zip(self.built, self.built[1:]):
            if c.kind == show.FRAME and c.points:
                self.assertEqual(lite.waits(c.points), 0, c.label)
                if nxt.at - c.at < lite.SHORT_LIVED * BAR:
                    self.assertFalse(c.cnf and c.cnf[lite.SIZE], c.label)
        frames = [c for c in self.built if c.kind == show.FRAME and c.role in ("picture", "word")]
        for a, b in zip(frames, frames[1:]):
            self.assertGreaterEqual(b.at - a.at, 0.48)
        self.assertEqual(lite.waits([[0, 0, 1, 0]] * 5 + [[0, 0, 0, 0]] * 30 + [[9, 9, 1, 0]] * 5), 1)
        self.assertEqual(lite.waits([[0, 0, 0, 0]] * 40 + [[9, 9, 1, 0]] * 5), 0)

    def test_no_look_twice_running(self):
        lit = [c for c in self.built if c.kind != show.BLACKOUT]
        for a, b in zip(lit, lit[1:]):
            if a.pick != b.pick and a.role != "credit":
                self.assertNotEqual(a.base, b.base, f"{b.at:.1f}s {b.base}")

    def test_credits_readable_at_the_end(self):
        credits = [c for c in self.built if c.role == "credit"]
        self.assertEqual([c.credit for c in credits], ["THE TESTERS", "TEST SONG"])
        last_drop_end = BAR0 + 64 * BAR
        for c in credits:
            self.assertGreaterEqual(c.at, last_drop_end - 0.01)
            nxt = min(x.at for x in self.built if x.at > c.at)
            self.assertGreaterEqual(nxt - c.at, 2 * BAR - 0.05)
            self.assertEqual(len({p[2] for p in c.points if p[2]}) <= 3, True)
            self.assertFalse(c.cnf and any(c.cnf[i] for i in (6, 7, 8)), "a credit that spins cannot be read")
        self.assertEqual(self.built[-1].kind, show.BLACKOUT)

    def test_brand_now_and_then_and_can_be_left_out(self):
        roles = [c.role for c in self.built]
        self.assertEqual(roles.count("logo"), 1)
        without = build(seed=3, brand=False)
        self.assertFalse([c for c in without if c.role in ("logo", "party") or str(c.base).startswith("logo:")])


class WordTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.analysis = analysis()
        cls.composer = lite.Composer(cls.analysis, LYRICS, 3, None, "Test Song", "The Testers", None)
        cls.built = cls.composer.build()

    def test_every_sung_line_gets_a_moment(self):
        placed = [w for w in self.composer.words if w.placed]
        self.assertGreaterEqual(len(placed), 9)                    # ten lines outside the drop, one may find no room

    def test_moments_land_on_the_measured_onsets(self):
        onsets = [v["t"] for v in self.analysis["vocals"]]
        words = [w for w in self.composer.words if w.placed]
        self.assertTrue(all(w.snapped for w in words))
        for w in words:
            self.assertLess(min(abs(w.at - t) for t in onsets), 0.02)
            first = min((c for c in self.built if getattr(c, "source", None) == w.source), key=lambda c: c.at)
            self.assertLess(abs(first.at - w.at), 0.02, "the moment's first cue is not on the onset")

    def test_words_with_a_picture_get_it_first_then_the_word(self):
        both = 0
        for w in self.composer.words:
            mine = sorted((c for c in self.built if getattr(c, "source", None) == w.source), key=lambda c: c.at)
            if w.placed and w.icon:
                self.assertEqual([c.role for c in mine[:1]], ["picture"])
                both += "word" in [c.role for c in mine]
        self.assertGreaterEqual(both, 4)
        pictured = [w for w in self.composer.words if w.icon]
        self.assertGreaterEqual(len(pictured), 6)

    def test_a_counted_line_is_fingers_never_digits_sharing_a_frame(self):
        count = next(w for w in self.composer.words if w.source == ("refrain 1", 2))
        self.assertEqual((count.text, count.icon), ("", "icon:fingers"))
        mine = [c for c in self.built if getattr(c, "source", None) == count.source]
        self.assertTrue(mine and all(c.role == "picture" for c in mine))
        self.assertEqual(lite.key_word("uno dos tres cuatro"), ("", "icon:fingers"))

    def test_labels_and_reports_carry_no_words(self):
        shown = {w.text for w in self.composer.words if w.text and not w.icon}      # (a picture's label names the picture)
        self.assertTrue(shown)
        text = (" ".join(c.label for c in self.built) + self.composer.word_moment_report()).upper()
        for word in shown:
            self.assertNotRegex(text, rf"\b{word}\b")

    def test_words_change_look_and_never_overfill_a_frame(self):
        words = [c for c in self.built if c.role == "word"]
        self.assertGreaterEqual(len({c.base for c in words}), 4)
        self.assertTrue(all(8 <= len(c.points) <= art.DRAW_POINT_BUDGET for c in words if c.points))

    def test_without_lyrics_the_title_carries_it(self):
        built = build(None, seed=3)
        self.assertFalse([c for c in built if c.role == "word" and c.source and c.source[0] != "title"])
        self.assertTrue([c for c in built if c.role in ("title", "word")])


class KeywordTests(unittest.TestCase):
    def test_every_icon_in_the_maps_is_in_the_library(self):
        for word, icon in {**lite.KEYWORD_ICONS, **lite.HINT_ICONS}.items():
            self.assertEqual(library.get(icon).kind, "icon", word)
        self.assertGreaterEqual(len(lite.KEYWORD_ICONS), 150)
        self.assertGreaterEqual(len(set(lite.KEYWORD_ICONS.values())), 40)

    def test_key_word(self):
        self.assertEqual(lite.key_word("My heart is a drum")[1], "icon:heart")
        self.assertEqual(lite.key_word(""), ("", None))
        word, icon = lite.key_word("somewhere far along")
        self.assertTrue(word and icon is None)
        self.assertNotEqual(lite.key_word("a star above the city", 0)[0], lite.key_word("a star above the city", 1)[0])
        self.assertEqual(lite.key_word("somewhere far along", pictures={"along": "arrow"}), ("ALONG", "icon:arrow"))
        self.assertEqual(lite.key_word("somewhere far along", prefer=["far"])[0], "FAR")


class SongTests(unittest.TestCase):
    """The song object the tools use, on an analysis handed in (no private file needed)."""

    def setUp(self):
        self.song = lite.LiteSong(lite.Song("test-song", "Test Song (the remix)", "The Testers & Friends", seed=2), analysis())

    def test_module_contract(self):
        s = self.song
        self.assertEqual((s.TITLE, s.ARTIST, s.BPM, s.BAR0), ("Test Song (the remix)", "The Testers & Friends", BPM, BAR0))
        self.assertAlmostEqual(s.BAR, BAR)
        self.assertAlmostEqual(s.DURATION, BAR0 + 72 * BAR + 2.0, places=2)
        self.assertEqual([name for _, name in s.SECTIONS][-2:], ["outro", "credits"])
        self.assertEqual(s.SECTIONS, sorted(s.SECTIONS))
        self.assertEqual(s.validate(s.cues(LYRICS)), [])
        self.assertIn("drop", s.where(BAR0 + 20 * BAR).lower())
        self.assertIsInstance(s.slot_report(LYRICS, words=False), str)

    def test_drops_override(self):
        moved = lite.with_drops(analysis(), [16, 40])
        self.assertEqual([d["bar"] for d in moved["drops"]], [16, 40])
        self.assertEqual(sum(d["biggest"] for d in moved["drops"]), 1)
        built = lite.cues(moved, None, title="Test Song")
        self.assertEqual(lite.validate(built, moved), [])
        self.assertTrue(any(abs(c.at - (BAR0 + 40 * BAR)) < 0.02 and c.role == "drop" for c in built))

    def test_registry_is_public_safe(self):
        for slug, config in lite.registry().items():
            self.assertRegex(slug, r"^[a-z0-9-]+$")
            self.assertTrue(config.audio.startswith("music/"), "audio stays in the private music folder")
            self.assertIn(slug, songs.SONGS)
        self.assertEqual(list(songs.SONGS)[:len(songs.BESPOKE)], list(songs.BESPOKE), "bespoke shows are matched first")

    def test_spotify_still_finds_the_bespoke_show(self):
        """A lite version of a song that has a bespoke show never takes its place."""
        from types import SimpleNamespace
        library_ = songs.Library(log=lambda *a: None)
        for name in songs.BESPOKE:
            m = songs.load(name)
            playing = SimpleNamespace(track_id="not-listed", title=m.TITLE, artist=m.ARTIST, duration=m.DURATION)
            self.assertEqual(library_.name_for(playing), name)
        self.assertTrue(set(songs.SPOTIFY.values()) <= set(songs.SONGS))

    def test_library_skips_a_lite_song_with_no_analysis(self):
        from unittest import mock
        with mock.patch.object(lite, "ANALYSIS_DIR", Path("/nonexistent/analysis")):
            with self.assertRaises(FileNotFoundError):
                lite.song(next(iter(lite.registry())))
            logged = []
            lib = songs.Library(log=logged.append)
            self.assertEqual(set(lib.shows), set(songs.BESPOKE))
            self.assertEqual(len(logged), len(set(lite.registry()) - set(songs.BESPOKE)))   # a hand-built show wins


@unittest.skipUnless(importlib.util.find_spec("librosa") and importlib.util.find_spec("soundfile"), "needs librosa (the analysis)")
class AnalysisTests(unittest.TestCase):
    """The analysis on click tracks made here: a kick and a hat, quiet intro, a loud drop with bass."""

    SR = 22050

    def track(self, bpm, bar0, pattern, bars=(8, 8, 16, 8)):
        import numpy as np
        beat, sr = 60 / bpm, self.SR
        total = sum(bars)
        y = np.zeros(int((bar0 + total * 4 * beat + 1) * sr))
        t = np.arange(int(0.12 * sr)) / sr
        kick = np.sin(2 * np.pi * (50 + 90 * np.exp(-t * 40)) * t) * np.exp(-t * 28)
        rng = np.random.default_rng(1)
        hat = rng.standard_normal(int(0.03 * sr)) * np.exp(-np.arange(int(0.03 * sr)) / (0.006 * sr)) * 0.25
        snare = rng.standard_normal(int(0.1 * sr)) * np.exp(-np.arange(int(0.1 * sr)) / (0.025 * sr)) * 0.5
        def put(sound, at, gain=1.0):
            i = int(at * sr)
            y[i:i + len(sound)] += gain * sound[:len(y) - i]
        intro, build, drop, outro = bars
        for b in range(total):
            loud = intro + build <= b < intro + build + drop
            quiet = b < intro or b >= intro + build + drop
            for step, what in pattern:
                at = bar0 + (b * 4 + step) * beat
                if what == "k" and not (quiet and step):
                    put(kick, at, 1.0 if loud else 0.45)
                elif what == "s" and not quiet:
                    put(snare, at, 1.0 if loud else 0.4)
                elif what == "h":
                    put(hat, at, 1.0 if loud else 0.5)
            if not quiet:                                      # a bass note a bar, on the downbeat: quiet, then loud
                n = np.arange(int(3.6 * beat * sr)) / sr
                note = np.sin(2 * np.pi * 55 * n) * np.minimum(1, n * 40) * np.minimum(1, (n[-1] - n) * 40)
                put(note, bar0 + b * 4 * beat, 0.5 if loud else 0.12)
        return y / np.abs(y).max() * 0.9

    def analyse(self, y):
        import soundfile
        from tools import analyze_song
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "click.wav"
            soundfile.write(path, y, self.SR)
            return analyze_song.analyze(path, log=lambda *a: None)

    def check(self, bpm, bar0, pattern):
        a = self.analyse(self.track(bpm, bar0, pattern))
        self.assertAlmostEqual(a["bpm"], bpm, delta=0.15)
        beat = 60 / bpm
        off = (a["bar0"] - bar0) % (4 * beat)
        self.assertLess(min(off, 4 * beat - off), 0.03, f"the downbeat is {off:.3f} s off")
        drops = [d["bar"] + round((a["bar0"] - bar0) / (4 * beat)) for d in a["drops"]]
        self.assertEqual(drops, [16])
        self.assertEqual(lite.validate(lite.cues(a, None, title="Click"), a), [])

    def test_garage_tempo_downbeat_and_drop(self):
        four = [(0, "k"), (1, "k"), (2, "k"), (3, "k"), (1, "s"), (3, "s")] + [(i + 0.5, "h") for i in range(4)]
        self.check(134.0, 0.35, four)

    def test_drum_and_bass_is_not_read_at_half_or_two_thirds_time(self):
        dnb = [(0, "k"), (2.5, "k"), (1, "s"), (3, "s")] + [(i / 2, "h") for i in range(8)]
        self.check(174.0, 0.25, dnb)


@unittest.skipUnless(songs.find_audio("music/run.mp3").is_file() and importlib.util.find_spec("librosa"), "needs the private audio")
class RealAudioTests(unittest.TestCase):
    """On the one song whose grid was fitted and verified by hand (shows/run.py)."""

    def test_the_analysis_finds_the_hand_grid(self):
        from shows import run as bespoke
        from tools import analyze_song
        a = analyze_song.load("run") or analyze_song.run(songs.find_audio("music/run.mp3"), log=lambda *a: None, slug="run")
        self.assertAlmostEqual(a["bpm"], bespoke.BPM, delta=0.02)
        self.assertAlmostEqual(a["bar0"], bespoke.BAR0, delta=0.02)
        self.assertEqual([d["bar"] for d in a["drops"]], [24, 76])
        self.assertEqual([d["bar"] for d in a["drops"] if d["biggest"]], [76])

    def test_the_example_lite_shows_validate(self):
        """The public examples (your own songs, in music/lite_songs.json, are checked by tools.lite)."""
        for slug in json.loads(lite.SONGS_FILE.read_text()):
            try:
                song = lite.song(slug)
            except FileNotFoundError:
                continue
            with self.subTest(slug):
                self.assertEqual(song.validate(), [])


if __name__ == "__main__":
    unittest.main()
