"""The music shows, by name: `tools.render_video --song run`, `tools.music --song delilah`.

A song module gives TITLE, ARTIST, AUDIO (the private MP3's path), DURATION, BPM, BAR0, BAR, SECTIONS, and the
functions cues(lyrics=None), where(seconds) and slot_report(lyrics, words). shows/delilah.py and shows/run.py are
the two to copy from. SPOTIFY maps a Spotify track id to the show that plays when that track is playing
(lightelf/music.py); a track not listed is also matched by title and artist.
"""

from __future__ import annotations

import importlib
import re

SONGS = {"delilah": "shows.delilah", "run": "shows.run"}

# Spotify track id (the part after open.spotify.com/track/) -> show name
SPOTIFY = {
    "16iHE1uKRvAKd1Mt13udlV": "run",          # MPH, EV, Chris Lorenzo - Run
    "0Ftrkz2waaHcjKb4qYvLmz": "delilah",      # Fred again.., Delilah Montagu - Delilah (pull me out of this)
}

LENGTH_TOLERANCE = 1.5   # seconds: a longer gap means another version of the track (radio edit, extended mix)


def load(name: str):
    """The show module for a song name."""
    if name not in SONGS:
        raise SystemExit(f"No music show called {name!r}. There are: {', '.join(SONGS)}")
    return importlib.import_module(SONGS[name])


def _norm(text: str) -> str:
    text = re.sub(r"\(.*?\)|\[.*?\]| - .*$", "", text.lower())      # (feat. ...), [remix], " - Radio Edit"
    return re.sub(r"[^a-z0-9]+", "", text)


class Library:
    """Every song show, built once up front (building takes seconds; a song starting must not wait for it)."""

    def __init__(self, names=None, log=print) -> None:
        from lightelf.music import SongShow
        self.log = log
        self.modules = {name: load(name) for name in (names or SONGS)}
        self.shows = {name: SongShow(name, m.TITLE, m.cues()) for name, m in self.modules.items()}

    def name_for(self, state) -> str | None:
        name = SPOTIFY.get(state.track_id)
        if name is None:
            title, artists = _norm(state.title), _norm(state.artist)
            name = next((n for n, m in self.modules.items()
                         if _norm(m.TITLE) == title and _norm(m.ARTIST.split(",")[0]) in artists), None)
        return name if name in self.shows else None

    def find(self, state):
        """The SongShow for what Spotify is playing, or None (no show, or a different version of the track)."""
        name = self.name_for(state)
        if name is None:
            return None
        expected = self.modules[name].DURATION
        if state.duration and abs(state.duration - expected) > LENGTH_TOLERANCE:
            self.log(f"music    {state.title}: Spotify's version is {state.duration:.1f} s but the show was made for "
                     f"{expected:.1f} s (another edit?), so it is not played")
            return None
        return self.shows[name]
