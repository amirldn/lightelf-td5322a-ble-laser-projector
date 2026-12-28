"""Which songs of a Spotify playlist are ready for a laser show: audio, lyrics, and the show itself.

  .venv/bin/python -m tools.playlist fetch <playlist link>   # save its track list to music/playlist/ (private)
  .venv/bin/python -m tools.playlist                         # the status table: what's there, what's missing
  .venv/bin/python -m tools.playlist identities              # check Spotify Mix matching for all loaded scores

Each track wants its audio at music/<slug>.mp3, the SAME version as on Spotify (the table checks the length,
within songs.LENGTH_TOLERANCE), and optionally its lyrics, pasted as-is from a lyrics site, at
music/<slug>-lyrics.txt. Everything in music/ stays out of git.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MUSIC = ROOT / "music"
LISTS = MUSIC / "playlist"


def slug(title: str) -> str:
    """'On Sum - MPH Remix' -> 'on-sum-mph-remix'; '(feat. ...)' is dropped."""
    title = re.sub(r"\((feat|with)\.? [^)]*\)", "", title, flags=re.I)
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def fetch(link: str) -> Path:
    """Spotify's public embed page lists a playlist's tracks without an account (title, artists, length, id)."""
    m = re.search(r"playlist[/:]([A-Za-z0-9]{22})", link)
    if not m:
        raise SystemExit("That doesn't look like a Spotify playlist link.")
    request = urllib.request.Request(f"https://open.spotify.com/embed/playlist/{m.group(1)}",
                                     headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(request, timeout=20).read().decode("utf-8", "replace")
    data = re.search(r'<script id="__NEXT_DATA__" type="application/json">(.*?)</script>', page, re.S)
    entity = json.loads(data.group(1))["props"]["pageProps"]["state"]["data"]["entity"]
    tracks = [{"title": t["title"], "artist": t["subtitle"], "duration": t["duration"] / 1000.0,
               "id": t["uri"].rsplit(":", 1)[-1]} for t in entity["trackList"]]
    LISTS.mkdir(parents=True, exist_ok=True)
    path = LISTS / f"{slug(entity.get('name', 'playlist')) or 'playlist'}.json"
    path.write_text(json.dumps({"name": entity.get("name", ""), "tracks": tracks}, indent=1))
    print(f"Saved {len(tracks)} tracks to {path.relative_to(ROOT)}")
    return path


def load_tracks(path: Path | None) -> tuple[str, list[dict]]:
    path = path or max(LISTS.glob("*.json"), key=lambda p: p.stat().st_mtime, default=None)
    if path is None:
        raise SystemExit("No playlist saved yet: .venv/bin/python -m tools.playlist fetch <playlist link>")
    data = json.loads(path.read_text())
    if isinstance(data, list):   # the first save was Spotify's raw track list
        data = {"name": path.stem, "tracks": [{"title": t["title"], "artist": t["subtitle"],
                                                "duration": t["duration"] / 1000.0,
                                                "id": t["uri"].rsplit(":", 1)[-1]} for t in data]}
    return data["name"], data["tracks"]


def audio_length(path: Path) -> float | None:
    try:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                              str(path)], capture_output=True, text=True, timeout=20).stdout.strip()
        return float(out)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def show_for(track: dict) -> tuple[str, str]:
    """(show name, tier) for a track, or ("", "")."""
    from lightelf.spotify import PlayerState
    from shows import songs

    name = songs.SPOTIFY.get(track["id"])
    if name is None:
        state = PlayerState(True, track["id"], track["title"], track["artist"], track["duration"])
        name = next((n for n in songs.SONGS if _matches(songs, n, state)), None)
    if name is None:
        return "", ""
    if name in songs.BESPOKE:
        return name, "story" if name == "delilah" else "lite, hand-built"
    return name, "first pass (automatic)"


def _matches(songs, name, state) -> bool:
    try:
        module = songs.load(name)
    except Exception:
        return False
    return (songs._norm(module.TITLE) == songs._norm(state.title)
            and songs._norm(module.ARTIST.split(",")[0]) in songs._norm(state.artist))


def status(path: Path | None) -> None:
    from shows import songs

    name, tracks = load_tracks(path)
    print(f"{name}: {len(tracks)} tracks.  audio: music/<slug>.mp3 (same version as Spotify)   "
          f"lyrics: music/<slug>-lyrics.txt (optional)\n")
    print(f"{'#':>3}  {'slug':32} {'length':>6}  {'audio':14} {'lyrics':6}  show")
    counts = {"audio": 0, "lyrics": 0, "show": 0}
    for i, t in enumerate(tracks, 1):
        s = slug(t["title"])
        mp3, words = songs.find_audio(f"music/{s}.mp3"), MUSIC / f"{s}-lyrics.txt"
        if mp3.is_file():
            length = audio_length(mp3)
            if length is None:
                audio = "unreadable"
            elif abs(length - t["duration"]) <= songs.LENGTH_TOLERANCE:
                audio, counts["audio"] = "ok", counts["audio"] + 1
            else:
                audio = f"WRONG {length - t['duration']:+.0f}s"
        else:
            audio = "missing"
        lyrics = "ok" if words.is_file() else "-"
        counts["lyrics"] += words.is_file()
        show, tier = show_for(t)
        counts["show"] += bool(show)
        minutes = f"{int(t['duration'] // 60)}:{int(t['duration'] % 60):02d}"
        print(f"{i:3d}  {s[:32]:32} {minutes:>6}  {audio:14} {lyrics:6}  {f'{show} ({tier})' if show else '-'}")
        print(f"     {t['title']} - {t['artist']}")
    print(f"\n{counts['audio']}/{len(tracks)} with the right audio, {counts['lyrics']} with lyrics, "
          f"{counts['show']} with a show.")


def identities() -> None:
    """Preflight the same offline identity resolver used by the live night, without playing audio or lasers."""
    from lightelf.spotify import PlayerState
    from shows import songs

    lib = songs.Library(mix=True)
    lib.log = lambda _: None
    registered = set(lib.spotify.values()) & lib.shows.keys()
    preferred = {}
    for name, m in lib.modules.items():
        preferred.setdefault(m.AUDIO, name)
    fallback, failures = [], []
    for name in preferred.values():
        m = lib.modules[name]
        id_ = next((i for i, n in lib.spotify.items() if n == name), "Z" * 22)
        state = PlayerState(True, id_, m.TITLE, m.ARTIST, m.DURATION - 5.57)
        unseen = PlayerState(True, "Z" * 22, m.TITLE, m.ARTIST, m.DURATION - 5.57)
        title, artist = lib.audio_tags[name]
        local = PlayerState(True, f"spotify:local:test:test:test:{round(m.DURATION)}",
                            title or m.TITLE, artist or m.ARTIST, m.DURATION - 5.57)
        for source, sample in (("registered/metadata", state), ("unseen stream", unseen), ("local file", local)):
            if lib.find(sample) is not lib.shows[name]:
                failures.append(f"{name} ({source})")
        if name not in registered:
            fallback.append(name)
    print(f"\n{len(preferred)} distinct scored audio files: {len(registered)} shows with registered IDs, "
          f"{len(fallback)} using the metadata/local-file fallback, {len(failures)} failed the simulated Mix trim.")
    if fallback:
        print("Fallback (refresh the playlist export for any streaming tracks): " + ", ".join(fallback))
    missing = {}
    for t in songs.playlist_tracks():
        state = PlayerState(True, t["id"], t["title"], t["artist"], t["duration"])
        if lib.find(state) is None:
            missing[t["id"]] = f"{t['title']} — {t['artist']}"
    if missing:
        print("Saved playlist entries without a matching score: " + "; ".join(missing.values()))
    if failures:
        print("CHECK: " + ", ".join(failures))
        raise SystemExit(1)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("command", nargs="?", default="status", choices=["status", "fetch", "identities"])
    p.add_argument("link", nargs="?", help="fetch: the Spotify playlist link")
    p.add_argument("--list", type=Path, help="status: a saved playlist file (default: the newest)")
    args = p.parse_args()
    if args.command == "fetch":
        if not args.link:
            p.error("fetch needs the playlist link")
        fetch(args.link)
    elif args.command == "identities":
        identities()
    else:
        status(args.list)


if __name__ == "__main__":
    sys.exit(main())
