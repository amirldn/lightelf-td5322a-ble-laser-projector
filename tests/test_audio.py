"""Songs are read from the Music folder, with the project's own music/ folder behind it."""

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import nye_audio
from shows import audio


class FindTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root, self.library = Path(folder.name) / "repo", Path(folder.name) / "Music"
        (self.root / "music").mkdir(parents=True)
        (self.library / "Downloaded").mkdir(parents=True)
        self.files = self.root / "music" / "files.json"
        self.song = self.library / "Downloaded" / "Artist - Song.mp3"
        self.song.write_bytes(b"x")
        for p in (patch.object(audio, "ROOT", self.root), patch.object(audio, "FILES", self.files),
                  patch.object(audio.settings, "MUSIC_DIR", self.library)):
            p.start()
            self.addCleanup(p.stop)
        self.local = self.root / "music" / "song.mp3"

    def test_a_listed_song_plays_from_the_music_folder(self):
        self.local.write_bytes(b"y")
        self.files.write_text(json.dumps({"song.mp3": "Downloaded/Artist - Song.mp3"}))
        self.assertEqual(audio.find("music/song.mp3"), self.song)

    def test_otherwise_it_plays_from_the_project(self):
        self.assertEqual(audio.find("music/song.mp3"), self.local)
        self.files.write_text(json.dumps({"song.mp3": "Downloaded/Gone.mp3"}))
        self.assertEqual(audio.find("music/song.mp3"), self.local)
        for broken in ("not json", "[]", '{"song.mp3": 3}'):
            self.files.write_text(broken)
            self.assertEqual(audio.find("music/song.mp3"), self.local)

    def test_a_file_that_cannot_be_opened_is_not_used(self):
        self.files.write_text(json.dumps({"song.mp3": "Downloaded/Artist - Song.mp3"}))
        with patch.object(Path, "open", side_effect=PermissionError):
            self.assertFalse(audio._readable(self.song))

    def test_register_finds_a_file_by_name_and_keeps_the_list(self):
        self.files.write_text(json.dumps({"other.mp3": "Other.mp3"}))
        self.assertEqual(audio.register("song", "Artist - Song.mp3"), self.song)
        self.assertEqual(json.loads(self.files.read_text()),
                         {"other.mp3": "Other.mp3", "song.mp3": "Downloaded/Artist - Song.mp3"})
        self.assertEqual(audio.find("music/song.mp3"), self.song)
        with self.assertRaises(SystemExit):
            audio.register("nope", "Nope.mp3")


class CountdownTests(unittest.TestCase):
    def test_the_playlist_snapshot_stays_in_the_project(self):
        self.assertEqual(nye_audio.PLAYLIST, audio.ROOT / "music" / "playlist" / "after-eagle-rock.txt")


if __name__ == "__main__":
    unittest.main()
