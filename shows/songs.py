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
import math
import re
import subprocess
import unicodedata
from pathlib import Path

from shows.audio import find as find_audio

ROOT = Path(__file__).resolve().parent.parent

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
    "22L7bfCiAkJo5xGSQgmiIO": "all-of-the-lights",  # Kanye West - explicit album version (4:59)
    "7fhg7ofLpD5Maiy9Iy2PJC": "time-goes-by", # Take Van - Time Goes By (Far Away)
    "1vyzpZ8td4h4QNpuATl3ZX": "fumble",       # Sudley, piri - fumble (2:54 single)
    "0UYbhQk9tUzDeqjcsfDFRF": "anymore",      # YAZ - Anymore (2:30 single)
    "3FTtAV8d9qHyMjlvAGOPdu": "e-motions",    # Mura Masa, Erika de Casier - e-motions (2:48)
    "2uWeDFCzbpYm3qMBVktdsV": "bet-you-didnt-need",  # Daniel Allan (2:55)
    "65NUUJlvSt0gUQgfVbJrCJ": "counting-sammy-virji-remix",  # Hamdi (3:35)
    "4L0T3usCoeUO85dJeuxbBf": "good-morning",  # SHY FX (2:54)
    "2ZNIlj2LV2QrREeDGe7bdr": "lpstd93",      # Theodora (1:48)
    "0z3YYobsavHguLTgqg5GC1": "picture-in-my-mind",  # PinkPantheress (2:57)
    "4n358XQMHXd0xi6NazWdxr": "vex-oh",       # KAYTRANADA (2:42)
    "2mtdu6MIBEgmbnbOtNVkAk": "wanted",       # JEV (1:59)
    "3UVhnqrvb2ZuVFLuK7K9cK": "wildfire",     # FUZION, Zeli (2:57)
    "4Ls53fBNVfaXTROBi6X8Hw": "just-wanna-rock",  # Lil Uzi Vert - Just Wanna Rock
    "3BZEcbdtXQSo7OrvKRJ6mb": "montero-call-me-by-your-name",  # Lil Nas X - MONTERO (Call Me By Your Name)
    "68Dni7IE4VyPkTOH9mRWHr": "no-role-modelz",  # J. Cole - No Role Modelz
    "2gam98EZKrF9XuOkU13ApN": "promiscuous",  # Nelly Furtado, Timbaland - Promiscuous
    "2HALQBSAvpw1oCzL5QsrT2": "trojan-horse",  # Dave, Central Cee - Trojan Horse
    "6hgoYQDUcPyCz7LcTUHKxa": "calm-down",  # Rema - Calm Down
    "74tLlkN3rgVzRqQJgPfink": "money-trees",  # Kendrick Lamar, Jay Rock - Money Trees
    "3DarAbFujv6eYNliUTyqtz": "kiss-me-more",  # Doja Cat, SZA - Kiss Me More (feat. SZA)
    "554qQSs9lpRVq6TlaaiIKT": "esdeekid-4-raws",  # EsDeeKid - 4 Raws
    "34tz0eDhGuFErIuW3q4mPX": "on-bs",  # Drake, 21 Savage - On BS
    "3hbZsQXQNbPMBmgI7O0CTv": "big-drip",  # Fivio Foreign - Big Drip
    "4FAQjmX7e7JJaFE363uj86": "one-up",  # Central Cee - One Up
    "7iBKCNKl5UjxfOgyxnQ6q6": "foreigner",  # Pop Smoke, A Boogie Wit da Hoodie - Foreigner (feat. A Boogie Wit da Hoodie)
    "3sAXuKtlMOQKM7PHadkhyl": "sweetheart",  # Pop Smoke, Fivio Foreign - Sweetheart (feat. Fivio Foreign)
    "57FYmXLG6tuXkBuYDSB74C": "love-me-not",  # Skepta, Cheb Rabi, B Live - Love Me Not
    "1DPJFcgT9ttJYSY1H4YTbQ": "monster",  # Nines - Monster
    "4ckuS4Nj4FZ7i3Def3Br8W": "sneakin",  # Drake, 21 Savage - Sneakin’
    "0O3TAouZE4vL9dM5SyxgvH": "fashion-killa",  # A$AP Rocky - Fashion Killa
    "5oeKoJMi9g6GXEbtz1ta0f": "pmw-all-i-really-need",  # A$AP Rocky, ScHoolboy Q - PMW (All I Really Need) (feat. ScHoolboy Q)
    "3aSWXU6owkZeVhh94XxEWO": "sza-30-for-30",  # SZA, Kendrick Lamar - 30 For 30 (with Kendrick Lamar)
    "0CrcwVLUe8wzLUIXgjXVZJ": "kill-bill",  # SZA, Doja Cat - Kill Bill (feat. Doja Cat)
    "7rbECVPkY5UODxoOUVKZnA": "i-wonder",  # Kanye West - I Wonder
    "2X6b7zLdIxCejd6GqVcQ9M": "gambino-3005",  # Childish Gambino - 3005
    "0725YWm6Z0TpZ6wrNk64Eb": "super-rich-kids",  # Frank Ocean, Earl Sweatshirt - Super Rich Kids
    "6dOtVTDdiauQNBQEDOtlAB": "birds-of-a-feather",  # Billie Eilish - BIRDS OF A FEATHER
    "38e4Y5iUy6zRTm3SbSFgPC": "stay-here-4-life",  # A$AP Rocky, Brent Faiyaz - STAY HERE 4 LIFE (feat. Brent Faiyaz)
    "2fHFLyzAQYlguX5q0DfKlD": "good-times-jamie-xx",  # Jamie xx, Young Thug, Popcaan - I Know There's Gonna Be (Good Times)
    "2AOc7xsvFEDHfjL5nbkPfN": "joy-overcome",  # Joy Anonymous - JOY (Overcome)
    "4K4itwcuTopegq8qWQnRzk": "notion-waiting",  # NOTION, Willow Kayne - WAITING
    "42tBlHWL3VfDkUM2iWcc5p": "gummy",  # BROCKHAMPTON - GUMMY
    "2Zy7XVdxyZQB8xp5xbpJdl": "way-back",  # Travis Scott - way back
}

LENGTH_TOLERANCE = 1.5   # seconds: a longer gap means another version of the track (radio edit, extended mix)...
# ...except a shorter track matched by its id: Spotify Mix reports a track's length as its mix-out point (14-33 s early
# in the NYE playlist), but its positions are still the track's own time (checked by microphone against the MP3,
# 2026-12-19), so the show stays in time and simply stops where the next song takes over.

# For a never-before-seen stream ID only, and only for live Spotify (which may use Mix): a bounded, exact metadata match.
# A known full-length ID is not subject to this bound, and explicit alternate edits are never guessed.
MAX_UNVERIFIED_TRIM = 60.0
MAX_UNVERIFIED_FRACTION = 0.35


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


def _key(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text.casefold()) if c.isalnum())


def title_key(title: str) -> str:
    """Ignore featured-artist credits and punctuation, **not** remix/edit/version labels."""
    title = re.sub(r"[\[(]\s*(?:feat\.?|ft\.?|featuring|with)\s+[^)\]]*[)\]]", "", title, flags=re.I)
    title = re.sub(r"\s+(?:feat\.?|ft\.?|featuring)\s+.*?(?=\s+-\s+|[\[(]|$)", "", title, flags=re.I)
    return _key(title)


def artist_keys(artist: str) -> set[str]:
    return {key for part in re.split(r"[,/，]", artist) if (key := _key(part))}


def strict_match(title: str, artist: str, other_title: str, other_artist: str) -> bool:
    lead = _key(re.split(r"[,/，]", artist)[0])
    return bool(title_key(title) and title_key(title) == title_key(other_title)
                and lead and lead in artist_keys(other_artist))


def playlist_tracks(root: Path | None = None) -> list[dict]:
    """Offline catalogue lengths/IDs from all saved Spotify playlist exports, including legacy exports."""
    result = []
    for path in sorted((root or ROOT / "music" / "playlist").glob("*.json")):
        try:
            data = json.loads(path.read_text())
            tracks = data if isinstance(data, list) else data.get("tracks", [])
            if not isinstance(tracks, list):
                continue
        except (OSError, ValueError, AttributeError):
            continue
        for t in tracks:
            if not isinstance(t, dict):
                continue
            id_ = t.get("id") or str(t.get("uri", "")).rpartition(":")[2]
            title, artist = t.get("title"), t.get("artist") or t.get("subtitle")
            try:
                duration = float(t.get("duration")) / (1000 if "uri" in t and not t.get("id") else 1)
            except (TypeError, ValueError):
                continue
            if (isinstance(id_, str) and re.fullmatch(r"[A-Za-z0-9]{22}", id_)
                    and isinstance(title, str) and isinstance(artist, str) and math.isfinite(duration) and duration > 0):
                result.append(dict(id=id_, title=title, artist=artist, duration=duration))
    return result


def read_audio_tags(audio: str) -> tuple[str, str]:
    """Read the local file's actual tags at startup (optional ffprobe, never in the live cue loop)."""
    if not audio or not (path := find_audio(audio)).is_file():
        return "", ""
    try:
        result = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags=title,artist", "-of", "json",
                                 str(path)], capture_output=True, text=True, timeout=3)
        tags = json.loads(result.stdout).get("format", {}).get("tags", {})
        return tags.get("title") or "", tags.get("artist") or ""
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return "", ""


def local_length(track_id: str) -> float | None:
    # Spotify local-file URIs contain the full file length (whole seconds), unlike Mix's reported duration.
    if track_id.startswith("spotify:local:"):
        try:
            length = float(track_id.rsplit(":", 1)[-1])
            if math.isfinite(length) and length > 0:
                return length
        except ValueError:
            pass
    return None


class Library:
    """Every song show, built once up front (building takes seconds; a song starting must not wait for it)."""

    def __init__(self, names=None, log=print, *, mix=False) -> None:
        from lightelf.music import SongShow
        self.log = log
        self.mix = mix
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

        self.spotify = dict(SPOTIFY)
        self.catalog_ids = set()
        self.audio_tags = {}
        # Local aliases are needed for DJ edits whose credit in the score differs from the file tag.
        # Verify those only against a local URI's full length, never against an unrelated stream.
        if mix:
            tags = {}
            for n, m in self.modules.items():
                audio = str(getattr(m, "AUDIO", ""))
                if audio not in tags:
                    tags[audio] = read_audio_tags(audio)
                self.audio_tags[n] = tags[audio]
        candidates = {}
        for t in playlist_tracks():
            id_ = t["id"]
            self.catalog_ids.add(id_)
            if id_ not in SPOTIFY:
                matches = self._matches(t["title"], t["artist"], duration=t["duration"])
                if len(matches) == 1:
                    candidates.setdefault(id_, set()).add(matches[0])
        self.spotify.update({id_: next(iter(names)) for id_, names in candidates.items() if len(names) == 1})

    def _unique_audio(self, names):
        """The hand-built version wins over a lite demo of the exact same audio, not over another recording."""
        unique = {}
        for n in sorted(names, key=lambda n: n not in BESPOKE):
            audio = getattr(self.modules[n], "AUDIO", None) or n
            unique.setdefault(audio, n)
        return list(unique.values())

    def _matches(self, title, artist, *, duration=None, local=False):
        matches = []
        for n, m in self.modules.items():
            if duration is not None and abs(m.DURATION - duration) > LENGTH_TOLERANCE:
                continue
            if (strict_match(m.TITLE, m.ARTIST, title, artist)
                    or (local and strict_match(*self.audio_tags.get(n, ("", "")), title, artist))):
                matches.append(n)
        return self._unique_audio(matches)

    def name_for(self, state) -> str | None:
        name = self.spotify.get(state.track_id)
        if name is not None:
            return name if name in self.shows else None
        # Local URIs identify the full file duration independently of Mix.
        full = local_length(state.track_id)
        exact = self._matches(state.title, state.artist, duration=full, local=full is not None)
        if len(exact) == 1:
            return exact[0]
        if len(exact) > 1:
            close = [n for n in exact if abs(self.modules[n].DURATION - state.duration) <= LENGTH_TOLERANCE]
            return close[0] if len(close) == 1 else None
        if full is not None:
            return None
        # Keep legacy metadata matching for normal-length plays; it may omit edition labels,
        # so it must never by itself authorise a Mix trim.
        title, artists = _norm(state.title), _norm(state.artist)
        return next((n for n, m in self.modules.items()
                     if _norm(m.TITLE) == title and (artist := _norm(m.ARTIST.split(",")[0])) and artist in artists), None)

    def find(self, state):
        """Resolve a show without network or disk I/O. Mix keeps the track's own clock but may shorten its end."""
        name = self.name_for(state)
        if name is None:
            return None
        expected = self.modules[name].DURATION
        early = expected - state.duration if state.duration else 0.0
        exact = self._matches(state.title, state.artist)
        verified = self.spotify.get(state.track_id) == name
        local = local_length(state.track_id)
        local_verified = local is not None and abs(expected - local) <= LENGTH_TOLERANCE
        if state.track_id in self.catalog_ids and not verified:
            # A saved export with a different length/version is positive evidence against guessing.
            self.log(f"music    {state.title}: saved Spotify catalogue does not match the show's version, so it is not played")
            return None
        if (not verified and local is None and name not in exact
                and re.search(r"\b(?:remix|edit|version|instrumental|acoustic|remaster(?:ed)?|extended|sped up|slowed)\b",
                              f"{state.title} {self.modules[name].TITLE}", re.I)):
            self.log(f"music    {state.title}: another edit of the track, so the show is not played")
            return None
        if early > LENGTH_TOLERANCE and (verified or local_verified):
            self.log(f"music    {state.title}: Spotify ends it {early:.0f} s early (Mix), so the show plays until "
                     f"the next song takes over")
        elif (self.mix and local is None and early > LENGTH_TOLERANCE
              and re.fullmatch(r"[A-Za-z0-9]{22}", state.track_id) and exact == [name]
              and early <= min(MAX_UNVERIFIED_TRIM, expected * MAX_UNVERIFIED_FRACTION)):
            self.log(f"music    {state.title}: exact title/artist, {early:.1f} s shorter (possible Mix trim); playing the show "
                     f"on Spotify's clock (unverified ID {state.track_id})")
        elif abs(early) > LENGTH_TOLERANCE:
            self.log(f"music    {state.title}: Spotify's version is {state.duration:.1f} s but the show was made for "
                     f"{expected:.1f} s (another edit?), so it is not played")
            return None
        elif (not verified and local is None and exact == [name] and state.duration
              and re.fullmatch(r"[A-Za-z0-9]{22}", state.track_id)):
            # A full-length, exact version match confirms the ID for the rest of this rehearsal/night.
            self.spotify[state.track_id] = name
        return self.shows[name]
