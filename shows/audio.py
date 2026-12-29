"""Where each song's audio file is: your Music folder first, then the project's own music/ folder.

A show names its song by a short path, music/<slug>.mp3. The private file music/files.json (gitignored) says which
file in your Music folder that is, by its path inside settings.MUSIC_DIR:

    {"run.mp3": "Downloaded/MPH - Run.mp3"}

`python -m tools.lite --new <slug> --file "MPH - Run.mp3"` adds a line. A song that isn't listed, or whose file has
gone or can't be read, is looked for at music/<slug>.mp3 as before. Lyrics, analyses and playlists stay in music/.
"""

from __future__ import annotations

import json
from pathlib import Path

from shows import settings

ROOT = Path(__file__).resolve().parent.parent
FILES = ROOT / "music" / "files.json"


def library() -> Path:
    return Path(settings.MUSIC_DIR).expanduser()


def files() -> dict[str, str]:
    """{"<slug>.mp3": path inside the Music folder}, or {} without a readable list."""
    try:
        data = json.loads(FILES.read_text())
    except (OSError, ValueError):
        return {}
    return {k: v for k, v in data.items() if isinstance(v, str)} if isinstance(data, dict) else {}


def _readable(path: Path) -> bool:
    try:
        with path.open("rb") as file:         # not just is_file(): macOS can show a file it won't let us open
            return bool(file.read(1))
    except OSError:
        return False


def find(audio: str | Path) -> Path:
    """The file to play for a show's AUDIO. If there is none, the path in music/ where it could be put."""
    audio = Path(audio)
    if audio.is_absolute():
        return audio
    listed = files().get(audio.name)
    if listed and _readable(library() / listed):
        return library() / listed
    return ROOT / audio


def register(slug: str, file: str) -> Path:
    """List a file from the Music folder (its path, or just its name) as the audio for music/<slug>.mp3."""
    root = library()
    path = root / Path(file).expanduser()
    if not path.is_file():
        found = [p for p in root.rglob("*") if p.name == file and p.is_file()]
        if len(found) != 1:
            raise SystemExit(f"{'No file' if not found else 'More than one file'} called {file!r} in {root}.")
        path = found[0]
    if not path.is_relative_to(root):
        raise SystemExit(f"{path} is not in {root} (settings.MUSIC_DIR).")
    FILES.parent.mkdir(exist_ok=True)
    FILES.write_text(json.dumps({**files(), f"{slug}.mp3": str(path.relative_to(root))}, indent=1, ensure_ascii=False) + "\n")
    return path
