"""Follow the music: while Spotify plays a song that has a show, that song's cues own the wall.

Priority, highest first: the countdown and other hard cues (live.LiveRunner), then the playing song's show
(this module), then the all-night soft fill. A song show is a prebuilt cue list in song seconds
(shows/songs.py); MusicLayer maps it onto the show clock with an anchor,

    show time = anchor + song seconds,   anchor = (when Spotify was asked) - (its position) + audio latency,

re-read from the player twice a second. A gap between what the anchor predicts and what Spotify says of more
than SEEK_JUMP, confirmed by a second read (Spotify gives one stray read while it changes track), means a skip,
scrub or resume: the layer re-anchors and puts up the look that should already
be on the wall (a catch-up) before carrying on. Small differences are jitter in the reading and are smoothed.

Spotify Mix / crossfade (measured with Mix on): Spotify keeps reporting the outgoing song until its very last
fraction of a second, then reports the incoming one already a few seconds in (Mix started it under the outgoing
song's ending), with no position jumps and normal speed inside a song (eight transitions logged: 0-0.4 s left of the outgoing song, the incoming one
5.4-7.8 s in). So each show plays to the end of its song
and the next one joins part way in, synced to Spotify's position; the incoming song's first seconds play under the
outgoing show's ending. The layer logs each handover (a Mix transition, the next song from the top, or a skip)
and notes when a song plays off normal speed (Mix tempo-matching): the anchor follows that drift either way.

The layer never sends anything itself: LiveRunner asks it what is due and checks the hard-cue invariant.
"""

from __future__ import annotations

import asyncio
import math
from dataclasses import dataclass
from typing import Callable

from . import show
from .show import Cue

POLL_EVERY = 0.5        # seconds between reads of the player
READ_WAIT = 0.1         # a read still running in the background: look again this soon
IDLE_POLL = 2.0         # Spotify not running (a DJ's set): read this often
ERROR_GRACE = 3.0       # a song survives unreadable reads (Spotify busy, mid track change) this long
SEEK_JUMP = 0.3         # anchor moved more than this: a seek / skip / resume, not jitter
SMOOTH = 0.2            # how far a small difference pulls the anchor
PAUSE_GRACE = 8.0       # paused this long: hand the wall back to the night's fill
HARD_OVER_SONG = 8.0    # a hard cue landing mid-song stays up at least this long (or its hold, if shorter)
HANDOVER_LEFT = 15.0    # the outgoing song had at most this long left: a Mix transition / the next song, not a skip
JOINED_LATE = 0.8       # the incoming song was already this far in when it became the current track
SPEED_WINDOW = 8.0      # seconds of reads to judge playback speed over
SPEED_OFF = 0.015       # off normal speed by more than this fraction: say so (once per song)


@dataclass
class SongShow:
    name: str
    title: str
    cues: list[Cue]           # built (show.build), `at` in song seconds
    where: Callable[[float], str] | None = None   # song seconds -> 'bar 43.2  drop 1'


class MusicLayer:
    """player: has read() -> spotify.PlayerState; a player with `blocking = True` (SpotifyApp) is read in a thread, in
    the background, so the night's loop never waits for it.
    find_show(state) -> SongShow | None. latency: seconds the sound reaches the room after Spotify's position
    (Bluetooth speakers ~0.2; wired ~0)."""

    def __init__(self, player, find_show, *, latency: float = 0.0, log=print) -> None:
        self.player = player
        self.find_show = find_show
        self.latency = latency
        self.log = log
        self.blocking = getattr(player, "blocking", False)
        self._reading: asyncio.Future | None = None   # a read running in the background
        self.error_since: float | None = None         # unreadable reads since then, mid-song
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
        self.last = None              # the previous read of a track (for handovers)
        self.reads: list[tuple[float, float]] = []   # (sampled, position) of the current song, for its speed
        self.speed_noted = False
        self.pending_jump = None      # a jump seen once, waiting for a second read to confirm it

    # -- state ----------------------------------------------------------------------------

    @property
    def active(self) -> bool:
        """The song owns the wall (the night's soft fill waits)."""
        return self.song is not None and (self.playing or self.paused_for < PAUSE_GRACE)

    @property
    def paused_for(self) -> float:
        return math.inf if self.playing or self.paused_at == -math.inf else self._now - self.paused_at

    async def poll(self, now: float) -> str | None:
        """Look at the player; returns what changed ("start", "seek", "pause", "resume", "end", "unknown") or None.
        A blocking player is read in the background and its answer acted on at a later poll: a hung Spotify can never
        hold up a cue (the countdown's included), and each read carries the time it was taken, so acting on it a
        moment later costs no sync."""
        self._now = now
        if not self.blocking:
            return self._update(self.player.read(), now)
        if self._reading is None:
            self._reading = asyncio.ensure_future(asyncio.to_thread(self.player.read))
        if not self._reading.done():
            self.next_poll = now + READ_WAIT
            return None
        reading, self._reading = self._reading, None
        return self._update(reading.result(), now)

    def _update(self, state, now: float) -> str | None:
        self.next_poll = now + (IDLE_POLL if state.status == "not running" else POLL_EVERY)
        if state.status.startswith("error") and self.track_id:
            # one bad read mid-song (a timeout, a track change) is no news: the song keeps time from its anchor
            if self.error_since is None:
                self.error_since = now
            if now - self.error_since < ERROR_GRACE:
                return None
        self.error_since = None
        if not state.has_track or state.status in ("stopped", "not running") or state.status.startswith("error"):
            return self._end(state.status) if self.track_id else None
        if state.track_id != self.track_id:
            self.track_id = state.track_id
            self.log(self.handover(self.last, state))
            self.last, self.reads, self.speed_noted, self.pending_jump = state, [], False, None
            try:
                song = self.find_show(state)
            except Exception as error:               # never leave the previous song's show over this one
                self.log(f"music    {state.title}: could not look up its show ({error})")
                song = None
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
            self.reads = []
            self.log(f"music    resumed at {state.position:.1f} s")
            return "resume"
        if not state.playing and self.playing:
            self.playing, self.paused_at = False, now
            self.log(f"music    paused at {state.position:.1f} s: the look holds")
            return "pause"
        self.last = state
        if state.playing:
            anchor = state.sampled - state.position + self.latency
            if abs(anchor - self.anchor) > SEEK_JUMP:
                # Spotify sometimes gives one stray read while changing track (the old title with the new
                # track's position): act on a jump only once a second read agrees with it
                if self.pending_jump is None or abs(anchor - self.pending_jump) > SEEK_JUMP:
                    self.pending_jump = anchor
                    return None
                self.pending_jump = None
                self._anchor_to(state, reset=True)
                self.reads = []
                self.log(f"music    jumped to {state.position:.1f} s: re-synced")
                return "seek"
            self.pending_jump = None
            self.anchor += SMOOTH * (anchor - self.anchor)
            self._track_speed(state)
        return None

    @staticmethod
    def handover(last, state) -> str:
        """One log line saying how the current track changed (a Mix transition, the next song, or a skip)."""
        joined = f"{state.title} - {state.artist}"
        if last is None or not last.has_track:
            return f"music    {joined} playing, {state.position:.1f} s in"
        left = max(0.0, last.duration - last.position)
        if left <= HANDOVER_LEFT and state.position >= JOINED_LATE:
            return (f"music    Mix handover: {last.title} ended ({left:.1f} s left), {state.title} joined "
                    f"{state.position:.1f} s in (its first seconds played under {last.title}'s ending): synced to it")
        if left <= HANDOVER_LEFT:
            return f"music    next song: {state.title}, from the top"
        return (f"music    skipped: {last.title} left with {left:.0f} s to go, {state.title} "
                f"from {state.position:.1f} s")

    def _track_speed(self, state) -> None:
        """Note (once per song) when Spotify plays it off normal speed, as Mix does to match tempos."""
        self.reads.append((state.sampled, state.position))
        self.reads = [r for r in self.reads if r[0] >= state.sampled - SPEED_WINDOW]
        if len(self.reads) < 6 or self.reads[-1][0] - self.reads[0][0] < SPEED_WINDOW * 0.9:
            return
        n = len(self.reads)
        mt = sum(t for t, _ in self.reads) / n
        mp = sum(p for _, p in self.reads) / n
        speed = sum((t - mt) * (p - mp) for t, p in self.reads) / sum((t - mt) ** 2 for t, _ in self.reads)
        if abs(speed - 1.0) > SPEED_OFF and not self.speed_noted:
            self.speed_noted = True
            self.log(f"music    {state.title} is playing at {speed:.3f}x (Mix matching tempos?): the show follows")
        elif abs(speed - 1.0) <= SPEED_OFF / 2 and self.speed_noted:
            self.speed_noted = False
            self.log(f"music    {state.title} is back to normal speed")

    def _anchor_to(self, state, *, reset: bool) -> None:
        self.anchor = state.sampled - state.position + self.latency
        self.rejoin(self._now, catch_up=reset)

    def rejoin(self, now: float, *, catch_up: bool = True) -> None:
        """Pick the song up where it is now (after the operator switched following back on): the next cue is the
        first still ahead, and the look that should already be up is put back."""
        self._now = now
        song_now = now - self.anchor                # where the song is as heard in the room
        cues = self.song.cues
        self.i = next((k for k, c in enumerate(cues) if c.at > song_now), len(cues))
        self.catch_up = catch_up and self.i > 0
        self.dirty = True

    def _end(self, status: str) -> str:
        if self.song:
            self.log(f"music    {self.song.title}: {status}, the night's fill takes over")
        self.track_id, self.song, self.playing = "", None, False
        return "end"

    def set_latency(self, seconds: float) -> None:
        """Change the audio latency live: the anchor moves by the same amount at once (no re-sync, no catch-up), so a
        nudge is felt on the very next cue."""
        seconds = max(-1.0, min(2.0, seconds))
        self.anchor += seconds - self.latency
        self.latency = seconds

    def interrupted(self, now: float, hold: float | None = None) -> None:
        """Something else was sent (a hard cue, an operator message): the next song cue must stand alone."""
        self.dirty = True
        if hold is not None:
            self.quiet_until = max(self.quiet_until, now + min(hold, HARD_OVER_SONG))
            self.catch_up = False

    def look_again(self) -> None:
        """A show was made while its song may already be playing (tools/autopilot.py): look the track up afresh. A
        song whose show is on the wall is left alone."""
        if self.song is None:
            self.track_id, self.last, self.next_poll = "", None, -math.inf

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
