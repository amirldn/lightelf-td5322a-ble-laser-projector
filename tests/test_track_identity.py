"""Spotify version matching: no show-specific code needed for a newly imported track."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from lightelf.spotify import PlayerState
from shows import songs


def track(id_, title="New Song", artist="Artist", duration=174.1):
    return PlayerState(True, id_, title, artist, duration)


def module(title="New Song", artist="Artist", duration=174.1, audio="music/new-song.mp3"):
    return SimpleNamespace(TITLE=title, ARTIST=artist, DURATION=duration, AUDIO=audio, cues=lambda: [])


class TrackIdentityTests(unittest.TestCase):
    def library(self, modules=None, *, exports=(), mix=False, audio_tags=None):
        modules = modules or {"new-song": module()}
        with (patch.object(songs, "load", side_effect=modules.__getitem__),
              patch.object(songs, "SPOTIFY", {}),
              patch.object(songs, "playlist_tracks", return_value=list(exports)),
              patch.object(songs, "read_audio_tags", side_effect=lambda path: (audio_tags or {}).get(path, ("", "")))):
            return songs.Library(names=modules, log=lambda _: None, mix=mix)

    def test_playlist_export_automatically_registers_new_show_by_full_version(self):
        lib = self.library(exports=[{"id": "A" * 22, "title": "New Song (feat. Guest)",
                                     "artist": "Artist, Guest", "duration": 174.0}])
        self.assertEqual(lib.spotify["A" * 22], "new-song")
        self.assertIs(lib.find(track("A" * 22, duration=130)), lib.shows["new-song"])

    def test_wrong_catalog_version_is_never_treated_as_mix(self):
        lib = self.library(exports=[{"id": "B" * 22, "title": "New Song", "artist": "Artist", "duration": 150}], mix=True)
        self.assertIsNone(lib.find(track("B" * 22, duration=145)))

    def test_first_play_in_mix_of_a_new_unmapped_track(self):
        lib = self.library(mix=True)
        self.assertIs(lib.find(track("C" * 22, title="New Song (feat. Guest)", duration=168.5)), lib.shows["new-song"])
        self.assertNotIn("C" * 22, lib.spotify, "a guess is not a verified track ID")
        for title, artist, duration in [("New Song - Radio Edit", "Artist", 168.5),
                                        ("New Song (Remix)", "Artist", 168.5),
                                        ("New Song - Radio Edit", "Artist", 174.1),
                                        ("New Song", "Other Artist", 168.5),
                                        ("New Song", "Artist", 190),
                                        ("New Song", "Artist", 90)]:
            self.assertIsNone(lib.find(track("D" * 22, title, artist, duration)))

    def test_local_file_uses_the_full_length_in_the_uri_and_tag_alias(self):
        lib = self.library(mix=True, audio_tags={"music/new-song.mp3": ("Actual Tag", "Tag Artist")})
        uri = "spotify:local:Tag+Artist::Actual+Tag:174"
        self.assertIs(lib.find(track(uri, "Actual Tag", "Tag Artist", 140)), lib.shows["new-song"])
        self.assertIsNone(lib.find(track(uri[:-3] + "140", "Actual Tag", "Tag Artist", 140)))

    def test_normal_length_play_verifies_id_for_subsequent_mix(self):
        lib = self.library()
        id_ = "E" * 22
        self.assertIs(lib.find(track(id_)), lib.shows["new-song"])
        self.assertIs(lib.find(track(id_, duration=140)), lib.shows["new-song"])

    def test_ambiguous_metadata_does_not_guess(self):
        lib = self.library({"first": module(audio="first.mp3"), "second": module(audio="second.mp3")}, mix=True)
        self.assertIsNone(lib.find(track("F" * 22, duration=168.5)))

    def test_new_lite_track_uses_audio_tags_even_without_playlist_export(self):
        from tools import lite as tool
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "fresh.mp3").touch()
            config = root / "lite_songs.json"
            with (patch.object(tool, "MUSIC", root), patch.object(tool.lite, "MY_SONGS_FILE", config),
                  patch.object(songs, "LITE", {}), patch.object(songs, "SONGS", {}),
                  patch.object(songs, "SPOTIFY", {}), patch.object(songs, "read_audio_tags", return_value=("Fresh Title", "Original Artist"))):
                tool.add("fresh", log=lambda _: None)
            self.assertEqual(json.loads(config.read_text())["fresh"], {"title": "Fresh Title", "artist": "Original Artist"})

    def test_fumble_rehearsal_and_every_loaded_song_survive_mix_trim(self):
        with patch.object(songs, "read_audio_tags", return_value=("", "")):
            lib = songs.Library(log=lambda _: None, mix=True)
        fumble = PlayerState(True, "1vyzpZ8td4h4QNpuATl3ZX", "fumble (feat. piri)", "Sudley", 168.5, 14.9)
        self.assertIs(lib.find(fumble), lib.shows["fumble"])
        for name, m in lib.modules.items():
            with self.subTest(song=name):
                preferred = next(n for n, other in lib.modules.items() if other.AUDIO == m.AUDIO)
                id_ = next((id_ for id_, n in lib.spotify.items() if n == preferred), "Z" * 22)
                state = track(id_, m.TITLE, m.ARTIST, m.DURATION - 5.57)
                self.assertIs(lib.find(state), lib.shows[preferred])

    def test_export_parser_reads_current_and_legacy_formats(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "a.json").write_text(json.dumps({"tracks": [{"id": "A" * 22, "title": "New Song", "artist": "Artist", "duration": 174.1}]}))
            (root / "b.json").write_text(json.dumps([{"uri": "spotify:track:" + "B" * 22, "title": "Other", "subtitle": "Artist", "duration": 174100}]))
            (root / "bad.json").write_text("not json")
            self.assertEqual([t["duration"] for t in songs.playlist_tracks(root)], [174.1, 174.1])


if __name__ == "__main__":
    unittest.main()
