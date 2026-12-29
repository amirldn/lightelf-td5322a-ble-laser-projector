"""A lite music show for a song, in one go: analyse the MP3, build the show, check it, (render it).

  .venv/bin/python -u -m tools.lite run-lite                 # analyse (cached) -> build -> validate -> report
  .venv/bin/python -u -m tools.lite run-lite --render        # ... and the haze preview with the song, plus the
                                                             # cue list for the review page (renders/review/)
  .venv/bin/python -u -m tools.lite --new my-song            # add music/my-song.mp3 to music/lite_songs.json
                                                             # (--title/--artist, else looked up in the playlist
                                                             # export in music/playlist/), then as above
  .venv/bin/python -u -m tools.lite --new my-song --file "My Song.mp3"   # the same, for a file in your Music folder
  .venv/bin/python -u -m tools.lite --all                    # every music/*.mp3 with no show yet: add it and run it
  .venv/bin/python -u -m tools.lite --list                   # which songs have which show

A lite show (shows/lite.py) is built by rule from the analysis (tools/analyze_song.py) and the look library, so a
new song costs: the MP3 in music/, its lyrics page beside it (music/<slug>-lyrics.txt: yours, else looked up on
lrclib.net by title, artist and length, unless --no-lyrics), this command,
and a look at the report and the diagnostic picture (music/analysis/<slug>.png). If the picture shows a wrong
tempo, downbeat or drop, fix the song's entry in music/lite_songs.json (bpm, shift, drops, sung) and run again
with --force. Words are never printed unless you ask (--words).
"""

from __future__ import annotations

import argparse
import json
import re
import time
from collections import Counter
from pathlib import Path

from shows import audio as audio_files, lite, songs

ROOT = Path(__file__).resolve().parent.parent
MUSIC = ROOT / "music"
TRIES = 16          # arrangements to try before calling a song's show a failure


def _norm(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", re.sub(r"\(.*?\)|\[.*?\]", "", text.lower()))


def playlist_tracks() -> list[dict]:
    """Tracks from any playlist export in music/playlist/*.json, as {title, artist, spotify, duration (seconds)}.
    Reads both shapes an export comes in: {title, artist, id, duration s} and {title, subtitle, uri, duration ms}."""
    return [{"title": t["title"], "artist": t["artist"], "spotify": t["id"], "duration": t["duration"]}
            for t in songs.playlist_tracks(MUSIC / "playlist")]


def lookup(slug: str) -> dict:
    """What the playlist export knows about the song a slug names (its title, or its title with more after it,
    as in run-lite): {title, artist, spotify, duration} or {}."""
    key = _norm(slug)
    hits = [t for t in playlist_tracks() if _norm(t["title"]) and (_norm(t["title"]) == key or key.startswith(_norm(t["title"])))]
    return max(hits, key=lambda t: len(_norm(t["title"]))) if hits else {}


def shown() -> dict[str, str]:
    """Audio file name -> the show that plays it (a bespoke show before a lite one)."""
    out: dict[str, str] = {}
    for name in songs.BESPOKE:
        out[Path(songs.load(name).AUDIO).name] = name
    for slug, config in lite.registry().items():
        out.setdefault(Path(config.audio).name, slug)
    return out


def add(slug: str, title: str | None = None, artist: str | None = None, log=print) -> None:
    """Add music/<slug>.mp3 to the private song list, music/lite_songs.json (if it is not there)."""
    entries = json.loads(lite.MY_SONGS_FILE.read_text()) if lite.MY_SONGS_FILE.is_file() else {}
    if slug in entries:
        return
    audio = songs.find_audio(f"music/{slug}.mp3")
    if not audio.is_file():
        audio = MUSIC / f"{slug}.mp3"
    if not audio.is_file():
        raise SystemExit(f"Put the song at music/{slug}.mp3, or name one in your Music folder with --file (it is not in the repo).")
    found = lookup(slug)
    # The file's own tags are the source of truth when a new track is not yet in an exported playlist.
    tagged_title, tagged_artist = songs.read_audio_tags(str(audio))
    title = title or tagged_title or found.get("title") or slug.replace("-", " ").title()
    artist = artist or tagged_artist or found.get("artist") or ""
    if not artist:
        log(f"{slug}: no artist known (pass --artist, or edit music/lite_songs.json): the credits will be the title only")
    entry = {"title": title, "artist": artist}
    matching = [t for t in playlist_tracks() if songs.strict_match(title, artist, t["title"], t["artist"])]
    if matching:
        from tools.playlist import audio_length
        length = audio_length(audio)
        verified = next((t for t in matching if length is not None
                         and abs(length - t["duration"]) <= songs.LENGTH_TOLERANCE), None)
        if verified:
            entry["spotify"] = verified["spotify"]
            songs.SPOTIFY.setdefault(verified["spotify"], slug)
        else:
            log(f"{slug}: playlist ID not registered: verify the audio version and title/artist first")
    entries[slug] = entry
    songs.LITE[slug] = entry                                  # (the registry was read when this process started)
    songs.SONGS.setdefault(slug, "shows.lite")
    lite.MY_SONGS_FILE.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n")
    log(f"{slug}: added to music/{lite.MY_SONGS_FILE.name} as {title!r} by {artist or '?'}"
        + (f" (Spotify {entry['spotify']})" if entry.get("spotify") else ""))


def keep_seed(slug: str, seed: int, log=print) -> None:
    """Remember which arrangement of one of your own songs passed the checks."""
    entries = json.loads(lite.MY_SONGS_FILE.read_text()) if lite.MY_SONGS_FILE.is_file() else {}
    if slug in entries and entries[slug].get("seed", 0) != seed:
        entries[slug]["seed"] = seed
        lite.MY_SONGS_FILE.write_text(json.dumps(entries, indent=1, ensure_ascii=False) + "\n")
        log(f"{slug}: arrangement {seed} passed the checks, so that one is kept")


def run(slug: str, force: bool = False, render: bool = False, words: bool = False, log=print,
        find_lyrics: bool = False) -> list[str]:
    """Analysis -> show -> validation for one lite song. Returns the problems found ([] = good to play).
    find_lyrics: look its words up online if it has no lyrics page (tools/find_lyrics.py)."""
    from tools import analyze_song
    started = time.time()
    config = lite.registry()[slug]
    audio = songs.find_audio(config.audio)
    cached = None if force else analyze_song.load(Path(config.audio).stem)
    if cached is None:
        if not audio.is_file():
            raise SystemExit(f"Put the song at {config.audio} first (it is not in the repo).")
        log(f"{slug}: analysing {config.audio} ...")
        analysis = analyze_song.run(audio, config.bpm, config.shift, slug=Path(config.audio).stem)
    else:
        analysis = cached
    analysed = time.time() - started
    log(analyze_song.report(analysis))
    if find_lyrics:
        from tools import find_lyrics as finder
        finder.fetch(audio, config.title, config.artist, analysis["duration"], ROOT / config.lyrics, log)
    for seed in [config.seed] + ([] if config.seed else list(range(1, TRIES))):       # a seed you chose is kept
        config.seed = seed
        song = lite.LiteSong(config)
        composer = song.composer()
        built = composer.build()
        problems = song.validate(built)
        if not problems:
            break
    if seed and not problems:
        keep_seed(slug, seed, log)
    found = lookup(Path(config.audio).stem)
    if found.get("duration") and abs(found["duration"] - song.DURATION) > songs.LENGTH_TOLERANCE:
        log(f"\n  NOTE: this file is {song.DURATION:.1f} s but the playlist's track is {found['duration']:.1f} s: another edit? "
            f"(the show will not play for the playlist's version)")
    roles = Counter(getattr(c, "role", "?") for c in built)
    kinds = Counter(c.look.split(":")[0] for c in built if getattr(c, "look", None))
    looks = len({getattr(c, "base", c.key) for c in built})
    log(f"\n{slug}: {song.TITLE} by {song.ARTIST or '?'}   palette {composer.palette_name}   seed {config.seed}"
        f"   {'with' if composer.lyrics.strip() else 'no'} lyrics page")
    log(f"  {len(built)} cues, {looks} different looks: " + ", ".join(f"{n} {k}" for k, n in roles.most_common()))
    log("  from the library: " + ", ".join(f"{n} {k}" for k, n in kinds.most_common()))
    if composer.words:
        placed = [w for w in composer.words if w.placed]
        log(f"  words: {len(placed)} of {len(composer.words)} lines placed, {sum(1 for w in placed if w.icon)} with a picture, "
            f"{sum(1 for w in placed if w.snapped)} on a measured onset")
        log(composer.word_moment_report(words))
    for note in composer.notes:
        log(f"  note: {note}")
    log(f"  analysis {analysed:.1f} s{' (cached)' if cached else ''}, build + checks {time.time() - started - analysed:.1f} s")
    if problems:
        log("  PROBLEMS:\n    " + "\n    ".join(problems))
    else:
        log("  OK: sends in time, no frame over the point budget, rainbow only in the biggest drop, dark before every "
            "drop, no look twice running, credits up two bars each, ends dark")
    if render and not problems:
        from tools import render_video
        review = ROOT / "renders" / "review" / f"{slug}.json"
        render_video.write_cues(built, review, bar=lambda t: max(-1, int((t - song.BAR0) // song.BAR)))
        render_video.render_song(slug, haze=True)
    return problems


def listing(log=print) -> None:
    have = shown()
    for path in sorted({*MUSIC.glob("*.mp3"), *(MUSIC / name for name in audio_files.files())}):
        name = have.get(path.name)
        kind = ("story" if name == "delilah" else "lite, hand-built") if name in songs.BESPOKE else "first pass (automatic)" if name else "no show yet"
        lyrics = "lyrics" if (MUSIC / f"{path.stem}-lyrics.txt").is_file() else "no lyrics"
        log(f"  {path.name:40s} {kind:12s} {name or '':20s} {lyrics}")
    for slug, config in lite.registry().items():
        if not songs.find_audio(config.audio).is_file():
            log(f"  {config.audio:40s} missing      {slug}")


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("slug", nargs="*", help="lite song(s) from shows/ or music/lite_songs.json")
    p.add_argument("--new", action="store_true", help="add the slug(s) to music/lite_songs.json first (music/<slug>.mp3)")
    p.add_argument("--file", help="with --new: the song's file in your Music folder (its name, or its path in there)")
    p.add_argument("--title")
    p.add_argument("--artist")
    p.add_argument("--all", action="store_true", help="every music/*.mp3 that has no show yet")
    p.add_argument("--list", action="store_true", help="list the songs in music/ and their shows")
    p.add_argument("--force", action="store_true", help="analyse again even if there is a cached analysis")
    p.add_argument("--render", action="store_true", help="also render the haze preview with the song and write the cue list")
    p.add_argument("--no-lyrics", action="store_true", help="don't look a song's words up online (lrclib.net) when it has no page")
    p.add_argument("--words", action="store_true", help="print the words in the word table (your terminal only)")
    a = p.parse_args(argv)
    if a.list:
        listing()
        return
    slugs = list(a.slug)
    if a.all:
        have = shown()
        fresh = [path.stem for path in sorted(MUSIC.glob("*.mp3")) if path.name not in have]
        for slug in fresh:
            add(slug)
        slugs += fresh
        if not slugs:
            print("Every song in music/ has a show already.")
    elif a.new:
        if a.file:
            if len(slugs) != 1:
                p.error("--file goes with one slug")
            audio_files.register(slugs[0], a.file)
        for slug in slugs:
            add(slug, a.title, a.artist)
    elif not slugs:
        p.error("name a lite song, or use --all / --list")
    failed = {}
    for slug in slugs:
        if slug not in lite.registry():
            raise SystemExit(f"No lite song {slug!r} in shows/ or music/lite_songs.json (add it with --new). There are: {', '.join(lite.registry())}")
        try:
            problems = run(slug, a.force, a.render, a.words, find_lyrics=not a.no_lyrics)
        except Exception as error:            # one song's failure doesn't stop the batch
            problems = [f"{type(error).__name__}: {str(error).splitlines()[0]}"]
            print(f"{slug}: FAILED  {problems[0]}")
        if problems:
            failed[slug] = problems
        print()
    if len(slugs) > 1:
        print(f"{len(slugs) - len(failed)} of {len(slugs)} shows are good to play" + (f"; to fix: {', '.join(failed)}" if failed else ""))
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
