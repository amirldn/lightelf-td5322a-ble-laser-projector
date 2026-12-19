"""What Spotify is playing on this Mac: track, position and play state, read from the desktop app.

The Spotify app for macOS answers AppleScript, so no Spotify account, developer app or network call is needed:
`osascript` asks the running app for its current track and player position (to the millisecond). The first time,
macOS asks whether the terminal may control Spotify; that approval is the user's to give.

  .venv/bin/python -m lightelf.spotify          # print what's playing, twice a second (Ctrl-C to stop)

FakePlayer stands in for the app in simulations and tests: a scripted list of plays, seeks and pauses on a show
clock.
"""

from __future__ import annotations

import re
import subprocess
import time
from dataclasses import dataclass
from pathlib import Path

SEP = "\x1f"   # unit separator: never in a track name

_SCRIPT = f"""
if application "Spotify" is running then
  tell application "Spotify"
    set s to player state as string
    if s is "stopped" then return "stopped"
    set t to current track
    return s & "{SEP}" & (id of t) & "{SEP}" & (name of t) & "{SEP}" & (artist of t) & "{SEP}" & ¬
      (duration of t) & "{SEP}" & (player position as string)
  end tell
else
  return "not running"
end if
"""


@dataclass
class PlayerState:
    playing: bool
    track_id: str = ""            # the bare Spotify id, e.g. 16iHE1uKRvAKd1Mt13udlV
    title: str = ""
    artist: str = ""
    duration: float = 0.0         # seconds
    position: float = 0.0         # seconds into the track, at `sampled`
    sampled: float = 0.0          # when position was true, on the clock the reader was given
    status: str = "stopped"       # playing | paused | stopped | not running | error: ...

    @property
    def has_track(self) -> bool:
        return bool(self.track_id)


def parse(output: str, sampled: float) -> PlayerState:
    """The AppleScript answer -> PlayerState."""
    out = output.strip()
    if SEP not in out:
        return PlayerState(False, sampled=sampled, status=out or "stopped")
    try:
        state, uri, title, artist, duration_ms, position = out.split(SEP)[:6]
        duration, seconds = float(duration_ms) / 1000.0, float(position.replace(",", "."))
    except ValueError:              # an ad, an episode or a half-loaded track can answer "missing value"
        return PlayerState(False, sampled=sampled, status=f"error: unreadable answer {out[:60]!r}")
    # A Spotify track's id is the end of its uri; a local file's uri ends in its length in seconds instead (two
    # local files of the same length would look like one track), so a local file keeps its whole uri.
    track_id = uri if uri.startswith("spotify:local:") else uri.rsplit(":", 1)[-1]
    return PlayerState(state == "playing", track_id, title, artist, duration, seconds, sampled, state)


class SpotifyApp:
    """The Spotify desktop app on this Mac. read() blocks for one osascript call (~30-80 ms); the position is
    stamped at the middle of the call on `now` (the show clock), so the call's own delay cancels out."""

    blocking = True               # MusicLayer reads it in the background

    def __init__(self, now=time.time) -> None:
        self.now = now
        self.allowed = False      # until the first answer, macOS may be showing its permission prompt

    def read(self) -> PlayerState:
        before = self.now()
        try:
            # the very first call can sit on macOS's "allow this terminal to control Spotify?" prompt
            done = subprocess.run(["osascript", "-e", _SCRIPT], capture_output=True, text=True,
                                  timeout=3 if self.allowed else 120)
        except subprocess.TimeoutExpired:
            hint = "" if self.allowed else (" (macOS may be asking whether this terminal may control Spotify: "
                                            "click OK, or allow it in System Settings > Privacy & Security > "
                                            "Automation)")
            return PlayerState(False, sampled=self.now(), status=f"error: Spotify did not answer{hint}")
        except OSError as error:
            return PlayerState(False, sampled=self.now(), status=f"error: {error}")
        if done.returncode == 0:
            self.allowed = True
        sampled = (before + self.now()) / 2
        if done.returncode != 0:
            message = done.stderr.strip()[:200]
            if "-1743" in message or "Not authorized" in message:
                message = ("macOS has not allowed this terminal to control Spotify: System Settings > Privacy & "
                           "Security > Automation, then turn Spotify on for it")
            return PlayerState(False, sampled=sampled, status=f"error: {message}")
        return parse(done.stdout, sampled)


def crossfade_warning() -> str | None:
    """A note if Spotify's saved settings say crossfade is on. Spotify Mix (its DJ-style transitions) shows up here
    as crossfade too. Shows cope with it (lightelf/music.py: each show plays to the end of its song and the next
    joins a few seconds in, synced), so this only says what to expect. Newer Spotify versions keep the setting
    elsewhere and may leave a stale value in this file."""
    root = Path.home() / "Library" / "Application Support" / "Spotify"
    on, length = False, None
    for prefs in [root / "prefs", *root.glob("Users/*/prefs")]:
        try:
            text = prefs.read_text(errors="ignore")
        except OSError:
            continue
        on = on or re.search(r"^audio\.crossfade_v2=true$", text, re.M) is not None
        if (m := re.search(r"^audio\.crossfade\.time_v2=(\d+)$", text, re.M)):
            length = int(m.group(1)) / 1000.0
    if not on:
        return None
    seconds = f" ({length:.1f} s)" if length else ""
    return (f"Spotify crossfade or Mix looks on{seconds}. Shows still follow: Mix ends a song early (its show plays "
            "until then) and the next joins a few seconds in, synced to Spotify (watch for 'Mix handover' lines).")


class FakePlayer:
    """A scripted Spotify for simulations: events [(show_time, action, ...)] on a clock with now().

    ("play", track_id, title, artist, duration, position)   start a track at that position
    ("seek", position) · ("pause",) · ("resume",) · ("stop",)
    A track that reaches its end stops (no autoplay unless scripted).
    """

    def __init__(self, clock, events=()) -> None:
        self.clock = clock
        self.events = sorted(events, key=lambda e: e[0])
        self.state = PlayerState(False)
        self._anchor = 0.0     # show time at which position was 0 (while playing)
        self._held = 0.0       # position while paused

    def _apply(self, event) -> None:
        t, action, *args = event
        if action == "play":
            track_id, title, artist, duration, position = args
            self.state = PlayerState(True, track_id, title, artist, duration, position, t, "playing")
            self._anchor = t - position
        elif action == "seek" and self.state.has_track:
            if self.state.playing:
                self._anchor = t - args[0]
            else:
                self._held = args[0]
        elif action == "pause" and self.state.playing:
            self._held = t - self._anchor
            self.state.playing, self.state.status = False, "paused"
        elif action == "resume" and self.state.has_track and not self.state.playing:
            self._anchor = t - self._held
            self.state.playing, self.state.status = True, "playing"
        elif action == "stop":
            self.state = PlayerState(False, sampled=t)

    def read(self) -> PlayerState:
        now = self.clock.now()
        while self.events and self.events[0][0] <= now:
            self._apply(self.events.pop(0))
        s = self.state
        if s.has_track:
            position = now - self._anchor if s.playing else self._held
            if position >= s.duration:
                self.state = s = PlayerState(False, sampled=now)
                return s
            s.position, s.sampled = position, now
        return PlayerState(**vars(s))


def main() -> None:
    if (warning := crossfade_warning()):
        print("NOTE: " + warning)
    app = SpotifyApp()
    try:
        while True:
            s = app.read()
            if s.has_track:
                print(f"{s.status:8} {s.position:7.2f}/{s.duration:6.1f}s  {s.title} - {s.artist}  [{s.track_id}]",
                      flush=True)
            else:
                print(s.status, flush=True)
            time.sleep(0.5)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
