"""Follow the music: while Spotify plays a song that has a show, that song's cues own the wall.

Priority, highest first: the countdown and other hard cues (live.LiveRunner), then the playing song's show
(this module), then the all-night soft fill. A song show is a prebuilt cue list in song seconds
(shows/songs.py); MusicLayer maps it onto the show clock with an anchor,

    show time = anchor + song seconds,   anchor = (when Spotify was asked) - (its position) + audio latency,

re-read from the player twice a second. A gap between what the anchor predicts and what Spotify says of more
than SEEK_JUMP means a skip, scrub or resume: the layer re-anchors and puts up the look that should already
be on the wall (a catch-up) before carrying on. Small differences are jitter in the reading and are smoothed.

The layer never sends anything itself: LiveRunner asks it what is due and checks the hard-cue invariant.
"""

from __future__ import annotations

import asyncio
import math
from dataclasses import dataclass

from . import show
from .show import Cue

POLL_EVERY = 0.5        # seconds between reads of the player
SEEK_JUMP = 0.3         # anchor moved more than this: a seek / skip / resume, not jitter
SMOOTH = 0.2            # how far a small difference pulls the anchor
PAUSE_GRACE = 8.0       # paused this long: hand the wall back to the night's fill
HARD_OVER_SONG = 8.0    # a hard cue landing mid-song stays up at least this long (or its hold, if shorter)


@dataclass
class SongShow:
    name: str
    title: str
    cues: list[Cue]           # built (show.build), `at` in song seconds


class MusicLayer:
    """player: has read() -> spotify.PlayerState (SpotifyApp blocks, so it is read in a thread).
    find_show(state) -> SongShow | None. latency: seconds the sound reaches the room after Spotify's position
    (Bluetooth speakers ~0.2; wired ~0)."""

    def __init__(self, player, find_show, *, latency: float = 0.0, log=print) -> None:
        self.player = player
        self.find_show = find_show
        self.latency = latency
        self.log = log
        self.blocking = player.__class__.__name__ == "SpotifyApp"
        self.next_poll = -math.inf
        self.track_id = ""
        self.song: SongShow | None = None
        self.anchor = 0.0
        self.playing = False
        self.paused_at = -math.inf
        self.i = 0                    # next cue of the song
        self.catch_up = False         # put up the look that should already be showing
        self.dirty = True             # something other than the previous song cue was sent since
        self.quiet_until = -math.inf  # a hard cue owns the wall until then
        self._now = 0.0

    # -- state ----------------------------------------------------------------------------

    @property
    def active(self) -> bool:
        """The song owns the wall (the night's soft fill waits)."""
        return self.song is not None and (self.playing or self.paused_for < PAUSE_GRACE)

    @property
    def paused_for(self) -> float:
        return math.inf if self.playing or self.paused_at == -math.inf else self._now - self.paused_at

    async def poll(self, now: float) -> str | None:
        """Read the player; returns what changed ("start", "seek", "pause", "resume", "end", "unknown") or None."""
        self._now = now
        self.next_poll = now + POLL_EVERY
        state = await asyncio.to_thread(self.player.read) if self.blocking else self.player.read()
        if not state.has_track or state.status in ("stopped", "not running") or state.status.startswith("error"):
            return self._end(state.status) if self.track_id else None
        if state.track_id != self.track_id:
            self.track_id = state.track_id
            song = self.find_show(state)
            if song is None:
                was = self.song
                self.song = None
                self.log(f"music    now playing {state.title} - {state.artist}: no show, the night's fill plays")
                return "end" if was else "unknown"
            self.song, self.playing, self.paused_at = song, state.playing, -math.inf
            self._anchor_to(state, reset=True)
            self.log(f"music    {song.title}: show starts at {state.position:.1f} s into the song "
                     f"({len(song.cues)} cues)")
            return "start"
        if self.song is None:
            return None
        if state.playing and not self.playing:
            self.playing, self.paused_at = True, -math.inf
            self._anchor_to(state, reset=True)
            self.log(f"music    resumed at {state.position:.1f} s")
            return "resume"
        if not state.playing and self.playing:
            self.playing, self.paused_at = False, now
            self.log(f"music    paused at {state.position:.1f} s: the look holds")
            return "pause"
        if state.playing:
            anchor = state.sampled - state.position + self.latency
            if abs(anchor - self.anchor) > SEEK_JUMP:
                self._anchor_to(state, reset=True)
                self.log(f"music    jumped to {state.position:.1f} s: re-synced")
                return "seek"
            self.anchor += SMOOTH * (anchor - self.anchor)
        return None

    def _anchor_to(self, state, *, reset: bool) -> None:
        self.anchor = state.sampled - state.position + self.latency
        song_now = self._now - self.anchor          # where the song is as heard in the room
        cues = self.song.cues
        self.i = next((k for k, c in enumerate(cues) if c.at > song_now), len(cues))
        self.catch_up = reset and self.i > 0
        self.dirty = True

    def _end(self, status: str) -> str:
        if self.song:
            self.log(f"music    {self.song.title}: {status}, the night's fill takes over")
        self.track_id, self.song, self.playing = "", None, False
        return "end"

    def interrupted(self, now: float, hold: float | None = None) -> None:
        """Something else was sent (a hard cue, an operator message): the next song cue must stand alone."""
        self.dirty = True
        if hold is not None:
            self.quiet_until = max(self.quiet_until, now + min(hold, HARD_OVER_SONG))
            self.catch_up = False

    # -- cues -------------------------------------------------------------------------------

    def _commands(self, cue: Cue) -> list[str]:
        return show.standalone(cue) if self.dirty else cue.commands

    def due(self) -> float:
        """Show time to start sending the next song cue (inf when nothing is due)."""
        if not self.active or not self.playing or self.song is None:
            return math.inf
        if self.catch_up:
            return max(self._now, self.quiet_until)
        if self.i >= len(self.song.cues):
            return math.inf
        cue = self.song.cues[self.i]
        return max(self.anchor + cue.at - show.cue_seconds(self._commands(cue)), self.quiet_until)

    def take(self, now: float):
        """The cue to send now: (cue, commands, lands_at, is_catch_up) or None. A catch-up is the look that should already
        be up; it is dropped if it would delay the next cue."""
        self._now = now
        cues = self.song.cues
        if self.catch_up:
            self.catch_up = False
            cue = cues[self.i - 1]
            commands = show.standalone(cue)
            seconds = show.cue_seconds(commands)
            if self.i < len(cues):
                after = cues[self.i]
                after_start = self.anchor + after.at - show.cue_seconds(show.standalone(after))
                if now + seconds + show.COMMAND_GAP_SECONDS + show.MIN_SLACK_SECONDS > after_start:
                    return None
            return cue, commands, now + seconds, True
        cue = cues[self.i]
        self.i += 1
        commands = self._commands(cue)
        return cue, commands, self.anchor + cue.at, False

    def sent(self) -> None:
        self.dirty = False

    def skipped(self) -> None:
        self.dirty = True
