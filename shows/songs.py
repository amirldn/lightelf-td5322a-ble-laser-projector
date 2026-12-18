"""The music shows, by name: `tools.render_video --song run`, `tools.music --song delilah`.

A song module gives TITLE, ARTIST, AUDIO (the private MP3's path), DURATION, BPM, BAR0, BAR, SECTIONS, and the
functions cues(lyrics=None), where(seconds) and slot_report(lyrics, words). shows/delilah.py and shows/run.py are
the two to copy from.
"""

from __future__ import annotations

import importlib

SONGS = {"delilah": "shows.delilah", "run": "shows.run"}


def load(name: str):
    """The show module for a song name."""
    if name not in SONGS:
        raise SystemExit(f"No music show called {name!r}. There are: {', '.join(SONGS)}")
    return importlib.import_module(SONGS[name])
