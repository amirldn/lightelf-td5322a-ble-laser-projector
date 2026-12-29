"""Looking lyrics up and following their times, offline: a made-up site and made-up words."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from shows import lite, lyrics
from tools import find_lyrics
from tools import lite as maker

PLAIN = "a heart is made of paper\nthe river runs tonight"
TIMED = "[00:20.10] a heart is made of paper\n[00:28.00]\n[00:30.50] the river runs tonight (oh)"


def site(got=None, search=()):
    asked = []

    def ask(path, **what):
        asked.append((path, what))
        return got if path == "get" else list(search)
    return ask, asked


def record(seconds=200.0, synced=TIMED, words=PLAIN, title="Paper River", artist="The Band", **more):
    return dict(trackName=title, artistName=artist, duration=seconds, syncedLyrics=synced, plainLyrics=words, **more)


class Finding(unittest.TestCase):
    def test_only_title_artist_and_length_are_sent(self):
        ask, asked = site(record())
        self.assertEqual(find_lyrics.find("Paper River (feat. Someone)", "The Band, Someone", 200.4, ask), (TIMED, "timed"))
        self.assertEqual(asked, [("get", {"track_name": "Paper River", "artist_name": "The Band", "duration": 200})])
        self.assertNotIn("@", find_lyrics.CLIENT["User-Agent"])

    def test_another_versions_times_are_not_used(self):
        ask, _ = site(None, [record(seconds=260.0)])
        self.assertEqual(find_lyrics.find("Paper River", "The Band", 200, ask), (PLAIN, "words"))

    def test_other_songs_and_artists_are_not_taken(self):
        ask, _ = site(None, [record(title="Paper River (Remix)"), record(artist="Somebody Else")])
        self.assertEqual(find_lyrics.find("Paper River", "The Band", 200, ask), ("", "none"))

    def test_an_instrumental_has_no_words(self):
        ask, _ = site(record(synced=None, words=None, instrumental=True))
        self.assertEqual(find_lyrics.find("Paper River", "The Band", 200, ask), ("", "instrumental"))

    def test_your_own_page_wins_and_no_internet_is_no_disaster(self):
        def down(path, **what):
            raise ConnectionError("no internet")
        with tempfile.TemporaryDirectory() as folder:
            audio, page = Path(folder) / "song.mp3", Path(folder) / "song-lyrics.txt"
            self.assertEqual(find_lyrics.fetch(audio, "Paper River", "The Band", 200, log=lambda m: None, ask=down), "failed")
            self.assertFalse(page.exists())
            page.write_text("mine")
            self.assertEqual(find_lyrics.fetch(audio, "Paper River", "The Band", 200, log=lambda m: None, ask=down), "yours")
            self.assertEqual(page.read_text(), "mine")


class Following(unittest.TestCase):
    ANALYSIS = lite.synthetic(120, 0.0, [("intro", 8), ("build", 24), ("drop", 16), ("outro", 12)])

    def test_reads_a_page_with_times(self):
        self.assertEqual(lyrics.timed_lines(TIMED), [(20.1, "a heart is made of paper"), (30.5, "the river runs tonight")])
        self.assertEqual(lyrics.timed_lines("[00:10.0][01:10.0] <00:10.0>again <00:10.5>and again"),
                         [(10.0, "again and again"), (70.0, "again and again")])
        self.assertEqual(lyrics.timed_lines(PLAIN + "\n[Chorus: The Band]"), [])
        self.assertEqual([l.text for _, ls in lyrics.parse_lyrics(TIMED)[0] for l in ls], PLAIN.splitlines())

    def test_words_land_when_they_are_sung(self):
        composer = lite.Composer(self.ANALYSIS, TIMED, 1, None, "Paper River", "The Band", None)
        built = composer.build()
        self.assertEqual([w.at for w in composer.words], [20.0, 30.5])
        self.assertTrue(all(w.placed for w in composer.words))
        self.assertTrue(any(abs(c.at - 20.0) < .01 for c in built))

    def test_crowded_lines_are_thinned(self):
        page = "\n".join(f"[00:{s:02d}.00] the {w} river" for s, w in zip(range(20, 40), "abcdefghijklmnopqrst"))
        composer = lite.Composer(self.ANALYSIS, page, 1, None, "Paper River", "The Band", None)
        composer.build()
        times = [w.at for w in composer.words]
        self.assertGreaterEqual(min(b - a for a, b in zip(times, times[1:])), 1.8)

    def test_no_word_takes_a_drops_downbeat(self):
        page = "\n".join(f"[{s // 60:02d}:{s % 60:02d}.00] the {w} river" for s, w in zip(range(58, 72, 2), "abcdefg"))
        composer = lite.Composer(self.ANALYSIS, page, 1, None, "Paper River", "The Band", None)     # the drop: bar 32, 64 s
        built = composer.build()
        self.assertFalse([w.at for w in composer.words if 62 < w.at < 66])
        self.assertTrue(any(getattr(c, "role", "") == "drop" and abs(c.at - 64) < .01 for c in built))

    def test_the_biggest_drop_gets_its_hit_at_any_tempo(self):
        for bpm in (100, 123.4, 126, 140, 175.0):
            for bar0 in (0.0, 0.214, 0.733):
                analysis = lite.synthetic(bpm, bar0, [("intro", 16), ("build", 16), ("drop", 16), ("break", 24), ("build", 24), ("drop", 32), ("outro", 12)])
                for seed in range(3):
                    built = lite.Composer(analysis, "", seed, None, "Paper River", "The Band", None).build()
                    self.assertFalse([p for p in lite.validate(built, analysis) if "downbeat" in p], (bpm, bar0, seed))

    def test_a_rejected_arrangement_is_tried_again_and_the_good_one_kept(self):
        with tempfile.TemporaryDirectory() as folder:
            mine = Path(folder) / "lite_songs.json"
            mine.write_text(json.dumps({"paper": {"title": "Paper River", "artist": "The Band"}}))
            config = lite.Song("paper", "Paper River", "The Band")
            real = lite.LiteSong
            with (patch.object(lite, "MY_SONGS_FILE", mine), patch.object(lite, "registry", return_value={"paper": config}),
                  patch("tools.analyze_song.load", return_value=self.ANALYSIS), patch("tools.analyze_song.report", return_value=""),
                  patch.object(lite, "LiteSong", side_effect=lambda c: real(c, self.ANALYSIS)),
                  patch.object(real, "validate", autospec=True, side_effect=lambda song, built: [] if song.config.seed == 3 else ["no"])):
                self.assertEqual(maker.run("paper", log=lambda *_: None), [])
            self.assertEqual(json.loads(mine.read_text())["paper"]["seed"], 3)


if __name__ == "__main__":
    unittest.main()
