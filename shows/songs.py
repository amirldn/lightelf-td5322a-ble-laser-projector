"""The music shows, by name: `tools.render_video --song run`, `tools.music --song delilah`.

Two tiers. Story ("full max story mode", shows/delilah.py) is scored by hand round a storyboard. Lite is the
standard, held to MPH's Run (shows/run.py, also scored by hand, the benchmark); a lite song is an entry in
shows/lite_songs.json, built by rule from the song's analysis and the look
library (shows/lite.py, `python -m tools.lite <slug>`). Either way `load(name)` gives TITLE, ARTIST, AUDIO (the
private MP3's path), DURATION, BPM, BAR0, BAR, SECTIONS, and the functions cues(lyrics=None), where(seconds) and
slot_report(lyrics, words). SPOTIFY maps a Spotify track id to the show that plays when that track is playing
(lightelf/music.py); a track not listed is also matched by title and artist, a bespoke show before a lite one.
"""

from __future__ import annotations

import importlib
import json
import re
from pathlib import Path

BESPOKE = {"delilah": "shows.delilah", "run": "shows.run"}
# Every hand-built song show in shows/tracks/: shows/tracks/long_goodbye.py is the show for the song "long-goodbye"
# (its slug in the playlist), so builders never edit this file.
for _module in sorted(Path(__file__).with_name("tracks").glob("[a-z]*.py")):
    BESPOKE.setdefault(_module.stem.replace("_", "-"), f"shows.tracks.{_module.stem}")
LITE = {}                                     # slug -> its few settings (shows/lite.py): public examples + your songs
for _path in (Path(__file__).with_name("lite_songs.json"), Path(__file__).resolve().parent.parent / "music" / "lite_songs.json"):
    if _path.is_file():
        LITE.update(json.loads(_path.read_text()))
SONGS = {**BESPOKE, **{slug: "shows.lite" for slug in LITE if slug not in BESPOKE}}

# Spotify track id (the part after open.spotify.com/track/) -> show name
SPOTIFY = {
    **{entry["spotify"]: slug for slug, entry in LITE.items() if entry.get("spotify")},
    "16iHE1uKRvAKd1Mt13udlV": "run",          # MPH, EV, Chris Lorenzo - Run
    "5w9upngVRHNjdZcRC7Xxr2": "delilah",      # Fred again.., Delilah Montagu - Delilah (pull me out of this)
}

LENGTH_TOLERANCE = 1.5   # seconds: a longer gap means another version of the track (radio edit, extended mix)...
# ...except a shorter track matched by its id: Spotify Mix reports a track's length as its mix-out point (14-33 s early
# in the NYE playlist), but its positions are still the track's own time (checked by microphone against the MP3,
# 2026-12-19), so the show stays in time and simply stops where the next song takes over.


def load(name: str):
    """The show for a song name: a bespoke show's module, or a lite song (which needs its analysis: FileNotFoundError
    without one)."""
    if name not in SONGS:
        raise SystemExit(f"No music show called {name!r}. There are: {', '.join(SONGS)}")
    if name in BESPOKE:
        return importlib.import_module(BESPOKE[name])
    from . import lite
    return lite.song(name)


def _norm(text: str) -> str:
    text = re.sub(r"\(.*?\)|\[.*?\]| - .*$", "", text.lower())      # (feat. ...), [remix], " - Radio Edit"
    return re.sub(r"[^a-z0-9]+", "", text)


class Library:
    """Every song show, built once up front (building takes seconds; a song starting must not wait for it)."""

    def __init__(self, names=None, log=print) -> None:
        from lightelf.music import SongShow
        self.log = log
        self.modules = {}
        for name in (names or SONGS):
            try:
                self.modules[name] = load(name)
            except FileNotFoundError as missing:           # a lite song whose audio was never analysed on this machine
                log(f"music    {missing}")
            except Exception as broken:                     # a show file that doesn't even load must not stop the night
                log(f"music    {name}: its show does not build, so it plays without one ({broken!r})")
        self.shows = {}
        for name, m in list(self.modules.items()):
            try:
                self.shows[name] = SongShow(name, m.TITLE, m.cues(), getattr(m, "where", None))
            except Exception as broken:                     # one bad song must never stop the night: it just has no show
                log(f"music    {name}: its show does not build, so it plays without one ({broken})")
                del self.modules[name]

    def name_for(self, state) -> str | None:
        name = SPOTIFY.get(state.track_id)
        if name is None:
            title, artists = _norm(state.title), _norm(state.artist)
            # an artist that normalises to nothing (e.g. "$") would match every artist: those need their id
            name = next((n for n, m in self.modules.items()
                         if _norm(m.TITLE) == title and (artist := _norm(m.ARTIST.split(",")[0])) and artist in artists),
                        None)
        return name if name in self.shows else None

    def find(self, state):
        """The SongShow for what Spotify is playing, or None (no show, or a different version of the track). Only a
        track matched by its Spotify id may be shorter than its show (Mix ending it early): matched by title alone,
        a shorter track is likely a radio edit or a sped-up version, which the show would play out of time."""
        name = self.name_for(state)
        if name is None:
            return None
        expected = self.modules[name].DURATION
        early = expected - state.duration if state.duration else 0.0
        if early > LENGTH_TOLERANCE and SPOTIFY.get(state.track_id) == name:
            self.log(f"music    {state.title}: Spotify ends it {early:.0f} s early (Mix), so the show plays until "
                     f"the next song takes over")
        elif abs(early) > LENGTH_TOLERANCE:
            self.log(f"music    {state.title}: Spotify's version is {state.duration:.1f} s but the show was made for "
                     f"{expected:.1f} s (another edit?), so it is not played")
            return None
        return self.shows[name]
