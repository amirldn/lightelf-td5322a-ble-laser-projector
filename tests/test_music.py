"""Song shows following Spotify (lightelf/music.py inside the live runner), offline: virtual clock, fake laser,
scripted Spotify. No Bluetooth, no Spotify app.

  .venv/bin/python -m unittest tests.test_music -v
"""

from __future__ import annotations

import asyncio
import unittest

from lightelf import art, music, show
from lightelf.live import LiveRunner, SimLink, VirtualClock
from lightelf.show import frame
from lightelf.spotify import FakePlayer, PlayerState, parse
from shows import songs
from tests.stub_plan import StubPlan

LIB = songs.Library(log=lambda m: None)
RUN = songs.load("run")
RUN_ID = "16iHE1uKRvAKd1Mt13udlV"
H = 3600.0


def play(t, position=0.0, track=RUN_ID, title="Run", artist="MPH, EV, Chris Lorenzo", duration=RUN.DURATION):
    return (t, "play", track, title, artist, duration, position)


def simulate(events, start=-3 * H + 60, end=None, *, hard=None, locks=None, latency=0.0, with_countdown=False):
    clock = VirtualClock(start)
    link = SimLink(clock, connect_seconds=0.0)
    logs: list[tuple[float, str]] = []
    log = lambda m: logs.append((clock.now(), m))
    LIB.log = log
    layer = music.MusicLayer(FakePlayer(clock, events), LIB.find, latency=latency, log=log)
    plan = StubPlan(seed=3, hard=hard, locks=locks, with_countdown=with_countdown)
    runner = LiveRunner(plan, clock, link, log=log, end=end or start + 400, music=layer)
    asyncio.run(runner.run())
    return runner, logs


def song_sends(runner):
    return [s for s in runner.timeline if s.source == "song"]


def lands(anchor, cue, latency=0.0):
    return anchor + cue.at + latency


class SongFollowingTests(unittest.TestCase):
    def test_night_waits_until_2230_then_joins_a_track_on_its_clock(self):
        from types import SimpleNamespace
        from unittest.mock import patch
        from shows import night
        from tools.night import music_layer

        gate = night.SONG_SHOWS_START
        clock = VirtualClock(gate - 65)
        anchor = gate - 60
        player = FakePlayer(clock, [play(anchor)])
        args = SimpleNamespace(spotify=True, play=None, audio_latency=0)
        with (patch("lightelf.spotify.crossfade_warning", return_value=None),
              patch("lightelf.spotify.SpotifyApp", return_value=player)):
            layer = music_layer(args, clock, lambda _: None, night)
        runner = LiveRunner(night.NightPlan(), clock, SimLink(clock, connect_seconds=0),
                            music=layer, end=gate + 25, log=lambda _: None)
        asyncio.run(runner.run())
        sent = [s for s in runner.timeline if s.source.startswith("song")]
        self.assertTrue(any(s.source == "soft" and s.t < gate for s in runner.timeline))
        self.assertTrue(sent)
        self.assertTrue(all(s.t >= gate for s in sent))
        timed = song_sends(runner)
        self.assertTrue(any(s.t >= gate + 2 for s in timed))
        for s in timed:
            if s.t < gate + 2:
                # Polling discovers the already-playing song at the gate. The first
                # packet may use the runner's bounded join tolerance; later cues must sync.
                self.assertLessEqual(abs(s.late), show.LATE_TOLERANCE_SECONDS + 1e-6)
            else:
                self.assertAlmostEqual(s.t, anchor + s.cue.at, delta=0.02)

    def test_parse_reads_the_apple_script_answer(self):
        s = parse("playing\x1fspotify:track:abc\x1fRun\x1fMPH\x1f193840\x1f12,5\n", 7.0)
        self.assertEqual((s.playing, s.track_id, s.duration, s.position, s.sampled), (True, "abc", 193.84, 12.5, 7.0))
        self.assertEqual(parse("not running", 1.0).status, "not running")

    def test_a_whole_song_lands_on_its_beats_and_the_fill_waits(self):
        start = -3 * H + 60
        runner, logs = simulate([play(start + 20)], start, start + 20 + RUN.DURATION + 60)
        # Spotify only says a song has started once it has (read twice a second), so the opening look or two can
        # only be caught up; from 2 s in, every cue is sent ahead and lands on its beat
        sent = [s for s in song_sends(runner) if s.cue.at > 2.0]
        cues = LIB.shows["run"].cues
        self.assertEqual(len(sent), len([c for c in cues if c.at > 2.0]))
        self.assertLess(max(abs(s.late) for s in sent), 0.02)
        for s in sent:
            self.assertAlmostEqual(s.t, start + 20 + s.cue.at, delta=0.02)
        during = [s for s in runner.timeline if s.source == "soft" and start + 20.6 < s.t < start + 20 + RUN.DURATION]
        self.assertEqual(during, [])
        after = [s for s in runner.timeline if s.source == "soft" and s.t > start + 20 + RUN.DURATION]
        self.assertTrue(after, "the night's fill should come back when the song ends")

    def test_starting_part_way_through_puts_up_the_current_look_first(self):
        start = -3 * H + 60
        runner, logs = simulate([play(start + 5, position=90.0)], start, start + 70)
        cues = LIB.shows["run"].cues
        first = [s for s in runner.timeline if s.source.startswith("song")][0]
        current = [c for c in cues if c.at <= first.t - (start + 5 - 90.0)][-1]
        # the look that should already be up (unless sending it would delay the next one), then on the beat
        self.assertIn(first.cue, cues[cues.index(current):cues.index(current) + 2])
        anchor = start + 5 - 90.0
        for s in song_sends(runner):
            self.assertAlmostEqual(s.t, lands(anchor, s.cue), delta=0.02)

    def test_seeking_resyncs(self):
        start = -3 * H + 60
        runner, logs = simulate([play(start + 5), (start + 40, "seek", 120.0)], start, start + 70)
        self.assertTrue([m for _, m in logs if "jumped to" in m])
        anchor = start + 40 - 120.0
        after = [s for s in song_sends(runner) if s.t > start + 41.5]
        self.assertTrue(after)
        for s in after[1:]:
            self.assertAlmostEqual(s.t, lands(anchor, s.cue), delta=0.02)

    def test_a_long_pause_hands_back_to_the_fill_and_resume_resyncs(self):
        start = -3 * H + 60
        events = [play(start + 5), (start + 30, "pause"), (start + 60, "resume")]
        runner, logs = simulate(events, start, start + 100)
        paused = [s for s in runner.timeline if start + 30.6 < s.t < start + 60]
        self.assertFalse([s for s in paused if s.source == "song"])
        self.assertTrue([s for s in paused if s.source == "soft" and s.t > start + 30 + music.PAUSE_GRACE],
                        "after the grace period the fill should play")
        anchor = start + 60 - 25.0
        resumed = [s for s in song_sends(runner) if s.t > start + 61.5]
        self.assertTrue(resumed)
        for s in resumed[1:]:
            self.assertAlmostEqual(s.t, lands(anchor, s.cue), delta=0.02)

    def test_the_set_lists_own_moments_give_way_to_a_song(self):
        """You asked for songs to outrank the set list; only the countdown (a lock window) outranks a song."""
        start = -100.0 - 3 * H
        marker = lambda: [frame(-3 * H, "3 HOURS TO GO", art.to_points(art.text("3 HRS", height=150), 7, steps=2),
                                hold=30)]
        runner, logs = simulate([play(start + 10)], start, start + 150 + 180, hard=marker)   # (not the closing)
        self.assertEqual([s for s in runner.timeline if s.source == "hard"], [])
        self.assertTrue([m for _, m in logs if "a song is playing" in m])
        sent = [s for s in song_sends(runner) if s.cue.at > 2.0]
        self.assertEqual(len(sent), len([c for c in LIB.shows["run"].cues if 2.0 < c.at < 140.0 + 180]))
        self.assertLess(max(abs(s.late) for s in sent), 0.02)
        # with no song playing, the same moment plays as usual
        runner, _ = simulate([], start, start + 150 + 180, hard=marker)
        self.assertEqual(len([s for s in runner.timeline if s.source == "hard"]), 1)

    def test_nothing_from_the_song_inside_the_countdown_lock(self):
        runner, logs = simulate([play(-700.0)], -760.0, -400.0, with_countdown=True)
        (lock_start, lock_end), = runner.locks
        songs_sent = [s for s in runner.timeline if s.source.startswith("song")]
        self.assertTrue([s for s in songs_sent if s.t < lock_start], "the song plays until the lock")
        self.assertEqual([s for s in songs_sent if s.t > lock_start - 0.5], [])
        hard = [s for s in runner.timeline if s.source == "hard"]
        self.assertLess(max(abs(s.late) for s in hard), 0.01)

    def test_unknown_tracks_and_other_versions_play_the_fill(self):
        start = -3 * H + 60
        runner, _ = simulate([play(start + 5, track="zzz", title="Something Else", artist="Nobody")], start,
                             start + 60)
        self.assertEqual(song_sends(runner), [])
        runner, logs = simulate([play(start + 5, duration=240.0)], start, start + 60)
        self.assertEqual(song_sends(runner), [])
        self.assertTrue([m for _, m in logs if "another edit" in m])

    def test_mix_ending_a_song_early_still_plays_its_show_in_time(self):
        """Spotify Mix reports the length to its mix-out point (shorter) but keeps the track's own positions."""
        start = -3 * H + 60
        full = LIB.modules["run"].DURATION
        runner, logs = simulate([play(start + 5, duration=full - 25.0)], start, start + 60)
        sent = [s for s in song_sends(runner) if s.cue.at > 2.0]
        self.assertTrue(sent)
        self.assertLess(max(abs(s.late) for s in sent), 0.02)
        self.assertTrue([m for _, m in logs if "early (Mix)" in m])
        runner, logs = simulate([play(start + 5, duration=full - 60.0)], start, start + 60)   # a long Mix trim: same id
        self.assertTrue(song_sends(runner))
        # the same title under another id, shorter: a radio edit or a sped-up version, so the show would be out of time
        runner, logs = simulate([play(start + 5, track="RADIOEDIT", title="Run - Radio Edit", duration=full - 30.0)],
                                start, start + 60)
        self.assertEqual(song_sends(runner), [])
        self.assertTrue([m for _, m in logs if "another edit" in m])

    def test_time_goes_by_allows_mix_trim_for_far_away_release(self):
        released = PlayerState(True, "7fhg7ofLpD5Maiy9Iy2PJC", "Time Goes By", "Take Van", 118.9)
        unknown = PlayerState(True, "unknown", "Time Goes By", "Take Van", 118.9)
        self.assertIs(LIB.find(released), LIB.shows["time-goes-by"])
        self.assertIsNone(LIB.find(unknown))

    def test_audio_latency_moves_every_cue_later(self):
        start = -3 * H + 60
        runner, _ = simulate([play(start + 20)], start, start + 80, latency=0.2)
        sent = [s for s in song_sends(runner) if s.cue.at > 2.0]
        self.assertTrue(sent)
        for s in sent:
            self.assertAlmostEqual(s.t, start + 20 + s.cue.at + 0.2, delta=0.02)

    def test_a_mix_handover_joins_the_next_song_part_way_in_and_stays_synced(self):
        # measured with Spotify Mix on: the outgoing song is reported to its very end, then the incoming one
        # already a few seconds in
        start = -3 * H + 60
        delilah = songs.load("delilah")
        ends = start + 5 + RUN.DURATION - 0.3
        events = [play(start + 5), play(ends, 5.0, "0Ftrkz2waaHcjKb4qYvLmz", delilah.TITLE, delilah.ARTIST,
                                           delilah.DURATION)]
        runner, logs = simulate(events, start, ends + 40)
        said = [m for _, m in logs if "Mix handover" in m]
        self.assertEqual(len(said), 1, said)
        self.assertIn("joined 5.0 s in", said[0])
        anchor = ends - 5.0
        after = [s for s in song_sends(runner) if s.t > ends + 1.5]
        self.assertTrue(after)
        for s in after[1:]:
            self.assertAlmostEqual(s.t, lands(anchor, s.cue), delta=0.02)

    def test_handover_tells_a_mix_transition_from_the_next_song_and_a_skip(self):
        def st(pos, dur=200.0, title="A"):
            return PlayerState(True, title, title, "x", dur, pos, 0.0, "playing")
        self.assertIn("Mix handover", music.MusicLayer.handover(st(199.5), st(4.0, title="B")))
        self.assertIn("next song", music.MusicLayer.handover(st(199.5), st(0.1, title="B")))
        self.assertIn("skipped", music.MusicLayer.handover(st(60.0), st(0.0, title="B")))

    def test_playing_off_normal_speed_is_noted_once(self):
        logs = []
        layer = music.MusicLayer(None, lambda s: None, log=logs.append)
        for k in range(40):                       # 0.97x for 20 s, read every half second
            t = k * 0.5
            layer._track_speed(PlayerState(True, "id", "Song", "x", 200.0, 10 + 0.97 * t, t, "playing"))
        noted = [m for m in logs if "0.970x" in m]
        self.assertEqual(len(noted), 1, logs)

    def test_one_stray_read_does_not_resync(self):
        # seen while skipping with Mix on: one read with the old title and the new track's position, then the switch
        layer = music.MusicLayer(None, lambda st: None, log=lambda m: None)
        layer.song, layer.track_id, layer.playing, layer.anchor = music.SongShow("x", "Old", []), "id", True, 0.0
        class One:
            def __init__(self, s): self.s = s
            def read(self): return self.s
        stray = PlayerState(True, "id", "Old", "x", 200.0, 12.0, 117.0, "playing")
        layer.player = One(stray)
        self.assertIsNone(asyncio.run(layer.poll(117.0)))
        self.assertEqual(layer.anchor, 0.0)
        layer.player = One(PlayerState(True, "id", "Old", "x", 200.0, 12.5, 117.5, "playing"))
        self.assertEqual(asyncio.run(layer.poll(117.5)), "seek")

    def test_fake_player_reports_like_spotify(self):
        clock = VirtualClock(0.0)
        player = FakePlayer(clock, [play(1.0, 10.0, duration=20.0), (5.0, "pause"), (8.0, "resume")])
        clock.t = 3.0
        self.assertAlmostEqual(player.read().position, 12.0)
        clock.t = 7.0
        s = player.read()
        self.assertEqual((s.playing, round(s.position, 3)), (False, 14.0))
        clock.t = 9.0
        self.assertAlmostEqual(player.read().position, 15.0)
        clock.t = 30.0
        self.assertFalse(player.read().has_track)
        self.assertIsInstance(player.read(), PlayerState)


if __name__ == "__main__":
    unittest.main()


class PlayerTrouble(unittest.TestCase):
    """What a slow, confused or failing Spotify does to the music layer."""

    def state(self, t, status="playing", track="X1"):
        from lightelf.spotify import PlayerState
        if status.startswith("error"):
            return PlayerState(False, sampled=t, status=status)
        return PlayerState(status == "playing", track, "Song", "Artist", 200.0, t, t, status)

    def test_a_slow_read_never_holds_up_the_loop(self):
        import asyncio, time
        from lightelf.music import MusicLayer

        class Slow:
            blocking = True

            def read(_):
                time.sleep(0.4)
                return self.state(1.0)

        async def go():
            layer = MusicLayer(Slow(), lambda s: None, log=lambda m: None)
            began = time.monotonic()
            first = await layer.poll(0.0)
            waited = time.monotonic() - began
            await asyncio.sleep(0.5)
            return first, waited, await layer.poll(0.6)
        first, waited, later = asyncio.run(go())
        self.assertIsNone(first)
        self.assertLess(waited, 0.05)
        self.assertEqual(later, "unknown")              # the read arrived: a track with no show

    def test_a_bad_read_mid_song_is_ignored_but_a_lasting_one_ends_the_song(self):
        import asyncio
        from lightelf.music import MusicLayer, SongShow

        class Player:
            reads = []

            def read(_):
                return Player.reads.pop(0)
        logs = []
        layer = MusicLayer(Player(), lambda s: SongShow("x", "Song", []), log=logs.append)
        Player.reads = [self.state(0.0), self.state(0.5, "error: timed out"), self.state(1.0),
                        self.state(1.5, "error: busy"), self.state(3.0, "error: busy"), self.state(4.6, "error: busy")]
        events = [asyncio.run(layer.poll(t)) for t in (0.0, 0.5, 1.0, 1.5, 3.0, 4.6)]
        self.assertEqual(events, ["start", None, None, None, None, "end"])

    def test_a_show_lookup_that_throws_means_no_show(self):
        import asyncio
        from lightelf.music import MusicLayer, SongShow
        shows = iter([SongShow("a", "A", []), RuntimeError("broken module")])

        def find(state):
            got = next(shows)
            if isinstance(got, Exception):
                raise got
            return got

        class Player:
            reads = [self.state(0.0, track="A"), self.state(1.0, track="B")]

            def read(_):
                return Player.reads.pop(0)
        layer = MusicLayer(Player(), find, log=lambda m: None)
        self.assertEqual(asyncio.run(layer.poll(0.0)), "start")
        asyncio.run(layer.poll(1.0))
        self.assertIsNone(layer.song)                   # not A's show over B

    def test_an_unreadable_answer_is_an_error_not_a_crash(self):
        from lightelf.spotify import SEP, parse
        state = parse(SEP.join(["playing", "spotify:ad:x", "", "", "missing value", "0"]), 1.0)
        self.assertTrue(state.status.startswith("error"))
        self.assertFalse(state.has_track)
