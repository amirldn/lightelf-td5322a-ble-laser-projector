"""Look up a song's words on LRCLIB (lrclib.net, a free public lyrics database) and keep them beside its MP3.

  .venv/bin/python -m tools.find_lyrics my-song          # music/my-song.mp3 -> music/my-song-lyrics.txt

tools.lite and tools.autopilot do this by themselves for a song with no lyrics page. The song's title, main artist and
length are sent, and nothing else. A page that is already there is never touched: yours always wins. The words stay in
music/, which git ignores; like the songs, they belong to whoever wrote them, so keep them to yourself.

Many songs there have a time for every line. Those are kept only when the length matches this recording: another
version's times would put every line in the wrong place, so then only its words are used.
"""

from __future__ import annotations

import re
import sys
import time
from pathlib import Path

from shows import songs

URL = "https://lrclib.net/api/"
CLIENT = {"User-Agent": "laser-show-maker/1.0"}      # they ask who is calling: the program, never the person
TIMEOUT = 8.0
LONGEST_WAIT = 5.0        # asked to come back later than this: do without


def _ask(path: str, **what):
    """The answer as JSON, or None when it isn't there. Raises OSError (requests' errors are) when it can't be asked."""
    import requests                                   # comes with librosa, which every automatic show needs anyway

    for last in (False, True):
        answer = requests.get(URL + path, params=what, headers=CLIENT, timeout=TIMEOUT)
        if answer.status_code in (429, 503) and not last:
            try:
                wait = float(answer.headers.get("Retry-After", 1))
            except ValueError:
                wait = LONGEST_WAIT + 1
            if wait <= LONGEST_WAIT:
                time.sleep(wait * 1.2)
                continue
        if answer.status_code == 404:
            return None
        answer.raise_for_status()
        return answer.json()


def _bare(title: str) -> str:
    """The title without its featured artists."""
    return re.sub(r"\s*[\[(]\s*(?:feat\.?|ft\.?|featuring|with)\s[^)\]]*[)\]]", "", title, flags=re.I).strip() or title


def find(title: str, artist: str, seconds: float, ask=_ask) -> tuple[str, str]:
    """(the words, how they were found: "timed", "words", "instrumental" or "none")."""
    lead = re.split(r"[,/，]", artist)[0].strip()
    if not title or not lead:
        return "", "none"
    found = [ask("get", track_name=_bare(title), artist_name=lead, duration=round(seconds))]
    if not (found[0] and found[0].get("syncedLyrics")):
        found += ask("search", track_name=_bare(title), artist_name=lead) or []
    # a search is by keyword: only this very song, by this artist
    found = [r for r in found if isinstance(r, dict)
             and songs.title_key(r.get("trackName") or "") == songs.title_key(title)
             and songs._key(lead) in songs._key(r.get("artistName") or "")]
    off = lambda r: abs((r.get("duration") or 0) - seconds)
    found.sort(key=off)
    same = [r for r in found if off(r) <= songs.LENGTH_TOLERANCE]
    for r in same:
        if r.get("syncedLyrics"):
            return r["syncedLyrics"], "timed"
    if same and same[0].get("instrumental"):
        return "", "instrumental"
    for r in found:                                   # another version, or no times: only the words
        if r.get("plainLyrics"):
            return r["plainLyrics"], "words"
    return "", "none"


def fetch(audio: Path, title: str, artist: str, seconds: float, page: Path | None = None, log=print, ask=_ask) -> str:
    """Write the lyrics page for `audio` if it has none. Never raises: a show without words is still a show."""
    page = page or audio.with_name(f"{audio.stem}-lyrics.txt")
    if page.exists():
        return "yours"
    try:
        text, how = find(title, artist, seconds, ask)
    except Exception as error:                        # no internet, or the site is down
        log(f"{audio.stem}: could not look for lyrics ({type(error).__name__}), so the show uses the title's words")
        return "failed"
    if text:
        page.write_text("# Found on lrclib.net. Change it as you like, or put your own page here instead.\n" + text.strip() + "\n")
    log(f"{audio.stem}: " + {"timed": "lyrics found, with a time for every line",
                             "words": "lyrics found, without times that fit this version: lines are matched to the singing",
                             "instrumental": "listed as instrumental: no words",
                             "none": "no lyrics found, so the show uses the title's words"}[how])
    return how


def main() -> None:
    from tools.playlist import audio_length

    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for slug in sys.argv[1:]:
        audio = songs.ROOT / "music" / f"{slug}.mp3"
        if not audio.is_file():
            raise SystemExit(f"There is no music/{slug}.mp3.")
        title, artist = songs.read_audio_tags(str(audio))
        if fetch(audio, title, artist, audio_length(audio) or 0.0) == "yours":
            print(f"{slug}: has a lyrics page already, left as it is")


if __name__ == "__main__":
    main()
