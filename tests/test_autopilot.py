"""The autopilot offline: hearing a beat, live looks that land on it, and shows made while it runs. No Bluetooth, Spotify,
microphone or real songs."""

import asyncio
import os
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

from lightelf import ears, live, music, show
from lightelf.spotify import PlayerState
from shows import library, lite, livefill, songs
from tools import autopilot


def beats(bpm: float, seconds: float, first: float = 0.25, loud=lambda t: 1.0) -> np.ndarray:
    """A kick on every beat and a quieter hat between them."""
    t = np.arange(int(seconds * ears.RATE)) / ears.RATE
    beat = 60 / bpm
    since, off = (t - first) % beat, (t - first + beat / 2) % beat
    kick = np.sin(2 * np.pi * 60 * since) * np.exp(-since * 18)
    hat = np.random.default_rng(1).normal(size=len(t)) * np.exp(-off * 60) * 0.15
    return ((kick + hat) * np.vectorize(loud)(t) * 0.5).astype(np.float32)


def listen(sound: np.ndarray):
    events, now = [], [0.0]
    tracker = ears.Tracker(lambda name: events.append((now[0], name)))
    for i in range(0, len(sound), 220):
        now[0] = min(len(sound), i + 220) / ears.RATE
        tracker.feed(sound[i:i + 220], now[0])
    return tracker.heard, events


class Hearing(unittest.TestCase):
    def test_finds_the_tempo_and_the_beat(self):
        for bpm in (100.0, 126.0, 174.0):
            heard, _ = listen(beats(bpm, 12))
            self.assertTrue(heard.sure and heard.playing)
            self.assertAlmostEqual(heard.bpm, bpm, delta=0.6)
            off = (heard.next_beat(12) - 0.25 + 30 / bpm) % (60 / bpm) - 30 / bpm
            self.assertLess(abs(off), 0.04, bpm)

    def test_bass_coming_back_is_a_drop_and_bars_count_from_it(self):
        heard, events = listen(beats(120, 20, loud=lambda t: 0.08 if 8 < t < 14.25 else 1.0))
        drops = [t for t, name in events if name == "drop" and t > 9]
        self.assertEqual(len(drops), 1)
        self.assertLess(drops[0] - 14.25, 0.6)
        off = (heard.next_beat(20, 4) - 14.25 + 1) % 2 - 1
        self.assertLess(abs(off), 0.06)

    def test_silence_and_music_are_told_apart(self):
        sound = np.concatenate([beats(120, 5), np.zeros(5 * ears.RATE, np.float32), beats(120, 3)])
        self.assertEqual([name for _, name in listen(sound)[1] if name != "drop"], ["music", "silence", "music"])

    def test_the_microphone_is_never_written_to_a_file(self):
        command = ears.Ears().command()
        self.assertEqual(command[-1], "pipe:1")
        self.assertIn("avfoundation", command)


class Looks(unittest.TestCase):
    def run_live(self, heard, seconds=60, script=()):
        clock = live.VirtualClock(0.0, script=script)
        plan = livefill.LivePlan(lambda: heard, seed=3)
        logs = []
        runner = live.LiveRunner(plan, clock, live.SimLink(clock, connect_seconds=0), log=logs.append, end=seconds)
        asyncio.run(runner.run())
        self.assertFalse([m for m in logs if "error" in m.lower() or "refused" in m], logs)
        return runner, plan

    def test_looks_land_on_the_beat_at_any_loudness(self):
        for level in (0.0, 0.5, 1.0):
            for bpm in (92.0, 128.0, 174.0):
                heard = ears.Heard(0.0, True, level, bpm, 0.2, True)
                runner, _ = self.run_live(heard, seconds=100)
                looks = [s.t for s in runner.timeline][2:]
                self.assertGreater(len(looks), 5)
                for t in looks:
                    self.assertLess(abs((t - 0.2 + 30 / bpm) % (60 / bpm) - 30 / bpm), 0.03, (level, bpm, t))

    def test_louder_is_busier(self):
        quiet, _ = self.run_live(ears.Heard(0.0, True, 0.1, 126.0, 0.0, True))
        loud, _ = self.run_live(ears.Heard(0.0, True, 1.0, 126.0, 0.0, True))
        self.assertGreater(len(loud.timeline), 2 * len(quiet.timeline))
        self.assertLessEqual(max(s.cue.energy for s in quiet.timeline), 2)
        self.assertGreaterEqual(min(s.cue.energy for s in loud.timeline), 4)

    def test_no_strobes_logos_or_reserved_looks(self):
        for energy in range(1, 6):
            plan = livefill.LivePlan(ears.Heard)
            pool = plan._pool(energy)
            self.assertGreater(len(pool), 4)
            self.assertFalse([e.id for e in pool if e.tags & {"strobe", "brand", "reserved"} or e.kind in ("logo", "nye")])

    def test_a_drop_is_answered_at_once(self):
        plan = livefill.LivePlan(ears.Heard)
        plan.dropped()
        cue = plan.next_soft(0.0, SimpleNamespace(energy_bias=0, recent=[]))
        self.assertLess(cue.seconds, 0.35)
        self.assertGreaterEqual(library.get(cue.look).energy, 4)

    def test_a_title_shows_once_per_song(self):
        plan = livefill.LivePlan(ears.Heard)
        ctx = SimpleNamespace(energy_bias=0, recent=[])
        shown = []
        for track in ("one", "one", "two"):
            plan.new_song(track, "Some Song (feat. Somebody) - Radio Edit")
            shown.append(plan.next_soft(0.0, ctx).label)
        self.assertEqual([s == "title: SOME SONG" for s in shown], [True, False, True])

    def test_works_with_nothing_to_hear_and_takes_the_operators_keys(self):
        runner, plan = self.run_live(ears.Heard(), script=[(10, "e 5"), (20, "f shapes"), (30, "e auto"), (40, "b"), (50, "m HELLO")])
        self.assertGreater(len(runner.timeline), 10)
        self.assertEqual((plan.level, plan.focus), (None, "shapes"))
        with self.assertRaises(ValueError):
            plan.set_focus("logo")


LINES = [(6.0, "a heart is made of paper"), (7.0, "too close to show"), (12.4, "the river runs tonight"),
         (20.0, "a heart is made of paper"), (31.3, "under the moon again")]


class SungWords(unittest.TestCase):
    def play(self, heard, start=2.0, seconds=50):
        clock = live.VirtualClock(0.0)
        plan = livefill.LivePlan(lambda: heard, seed=3)
        plan.new_song("one", "Paper River")
        plan.words, plan.song_start = plan.sung(LINES), lambda: start
        runner = live.LiveRunner(plan, clock, live.SimLink(clock, connect_seconds=0), log=lambda *_: None, end=seconds)
        asyncio.run(runner.run())
        return runner, plan

    def test_words_and_pictures_land_as_they_are_sung(self):
        for heard in (ears.Heard(), ears.Heard(0.0, True, 1.0, 174.0, 0.2, True), ears.Heard(0.0, True, 0.1, 92.0, 0.2, True)):
            for start in (2.0, 2.37):
                runner, plan = self.play(heard, start)
                shown = {id(w.cue): w for w in plan.words}
                got = [(s.t, shown[id(s.cue)].at + start) for s in runner.timeline if id(s.cue) in shown]
                self.assertEqual(len(got), len(plan.words))
                self.assertLess(max(abs(a - b) for a, b in got), 0.1, got)
                self.assertGreater(len(runner.timeline), len(got) + 3)      # and looks between them

    def test_close_lines_are_thinned_and_a_paused_song_shows_none(self):
        plan = livefill.LivePlan(ears.Heard)
        self.assertEqual({w.cue.label.split("(")[1].split(" s")[0] for w in plan.sung(LINES)}, {"6.0", "12.4", "20.0", "31.3"})
        plan.words = plan.sung(LINES)
        self.assertIsNone(plan._word_due(6.0))

    def test_another_song_drops_the_words(self):
        plan = livefill.LivePlan(ears.Heard)
        plan.new_song("one", "One")
        plan.words = plan.sung(LINES)
        plan.new_song("two", "Two")
        self.assertEqual(plan.words, [])

    def test_a_song_is_looked_up_once_and_only_its_own_words_are_used(self):
        page = "\n".join(f"[00:{t:05.2f}] {line}" for t, line in LINES)
        asked, logs = [], []

        def find(*what):
            asked.append(what)
            return page, "timed"

        async def go():
            plan = livefill.LivePlan(ears.Heard)
            words = autopilot.Words(plan, log=logs.append, find=find)
            one, two = (PlayerState(True, t, "Paper River", "The Band", 200.0, 1.0, 10.0, "playing") for t in ("one", "two"))
            plan.new_song("one", one.title)
            words.song(one)
            await words.tasks["one"]
            self.assertTrue(plan.words)
            plan.new_song("two", two.title)
            words.song(two)
            looking = words.tasks["two"]
            plan.new_song("one", one.title)                 # skipped back before the answer came
            words.song(one)
            mine = plan.words
            await looking
            self.assertTrue(mine)
            self.assertIs(plan.words, mine)
        asyncio.run(go())
        self.assertEqual(asked, [("Paper River", "The Band", 200.0)] * 2)
        self.assertFalse([m for m in logs if any(line in m for _, line in LINES)])

    def test_no_internet_is_tried_again_next_time(self):
        def find(*_):
            raise ConnectionError

        async def go():
            words = autopilot.Words(livefill.LivePlan(ears.Heard), log=lambda *_: None, find=find)
            words.song(PlayerState(True, "one", "Paper River", "The Band", 200.0))
            await words.tasks["one"]
            self.assertEqual((words.known, words.tasks), ({}, {}))
        asyncio.run(go())

    def test_the_songs_start_is_known_while_it_plays(self):
        states = [PlayerState(True, "one", "A", "B", 200.0, 10.0 + i / 2, 100.0 + i / 2 + (0.02 if i % 2 else 0), "playing") for i in range(6)]
        states += [PlayerState(True, "one", "A", "B", 200.0, 90.0, 104.0, "playing"),
                   PlayerState(False, "one", "A", "B", 200.0, 90.0, 105.0, "paused")]
        follower = autopilot.Follower(SimpleNamespace(read=lambda: states.pop(0)))
        for _ in range(6):
            follower.read()
        self.assertAlmostEqual(follower.start("one"), 90.0, delta=0.03)
        self.assertIsNone(follower.start("two"))
        follower.read()
        self.assertEqual(follower.start("one"), 14.0)       # a jump is followed
        follower.read()
        self.assertIsNone(follower.start("one"))            # paused


class Shows(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.music = Path(self.folder.name)
        self.logs, self.made = [], []
        self.library = songs.Library(names=["echo"], log=lambda *_: None, mix=True)
        self.maker = autopilot.Maker(self.library, folder=self.music, log=self.logs.append, ready=self.made.append)

    def test_a_file_is_taken_once_it_has_stopped_growing(self):
        path = self.music / "new.mp3"
        path.write_bytes(b"1")
        self.assertEqual(self.maker.new_files(), [])
        path.write_bytes(b"12")
        self.assertEqual(self.maker.new_files(), [])
        self.assertEqual(self.maker.new_files(), [path])
        self.maker.done[path.name] = self.maker._stamp(path)
        self.assertEqual(self.maker.new_files(), [])

    def test_files_that_have_a_show_are_left_alone(self):
        (self.music / "echo.mp3").write_bytes(b"1")
        self.maker.new_files()
        self.assertEqual(self.maker.new_files(), [])

    def test_the_song_playing_now_goes_first(self):
        for name in ("aaa", "zzz-song"):
            (self.music / f"{name}.mp3").write_bytes(b"1")
        self.maker.heard = [PlayerState(True, "x", "Zzz Song", "Somebody", 100.0)]
        self.maker.new_files()
        self.assertEqual([p.stem for p in self.maker.new_files()], ["zzz-song", "aaa"])

    def test_a_second_copy_of_a_song_does_not_take_its_show_away(self):
        path = self.music / "another copy.mp3"
        path.write_bytes(b"1")
        track = self.library.modules["echo"]
        with (patch.object(autopilot, "identify", return_value=(track.TITLE, track.ARTIST)),
              patch.object(autopilot, "audio_length", return_value=track.DURATION)):
            self.assertFalse(asyncio.run(self.maker.make(path)))
        self.assertIn("has a show already", self.logs[-1])

    def test_names_come_from_spotify_then_the_tags_then_the_file(self):
        path = Path("The Band - Big Song.mp3")
        playing = PlayerState(True, "x", "Big Song (feat. Somebody)", "The Band, Somebody", 200.5)
        with patch.object(autopilot, "audio_length", return_value=200.0):
            with patch.object(songs, "read_audio_tags", return_value=("", "")):
                self.assertEqual(autopilot.identify(path), ("Big Song", "The Band"))
                self.assertEqual(autopilot.identify(path, [playing]), (playing.title, playing.artist))
                self.assertEqual(autopilot.identify(Path("big-song.mp3")), ("Big Song", ""))
            with patch.object(songs, "read_audio_tags", return_value=("Tagged", "Artist")):
                self.assertEqual(autopilot.identify(path), ("Tagged", "Artist"))

    def test_a_show_added_while_its_song_plays_joins_in(self):
        analysis = lite.synthetic(125, 0.2, [("intro", 8), ("build", 8), ("drop", 16), ("outro", 8)])
        module = lite.LiteSong(lite.Song("brand-new", "Brand New", "Somebody"), analysis)
        state = PlayerState(True, "N" * 22, "Brand New", "Somebody", module.DURATION, 30.0, 100.0, "playing")
        layer = music.MusicLayer(SimpleNamespace(read=lambda: state), self.library.find, log=lambda *_: None)
        self.assertEqual(asyncio.run(layer.poll(100.0)), "unknown")
        self.library.add("brand-new", module)
        layer.look_again()
        self.assertEqual(asyncio.run(layer.poll(100.0)), "start")
        self.assertEqual(layer.song.name, "brand-new")
        self.assertAlmostEqual(layer.anchor, 70.0)
        layer.look_again()                                  # a show on the wall is left alone
        self.assertEqual(layer.track_id, "N" * 22)

    def test_a_show_that_does_not_build_changes_nothing(self):
        broken = SimpleNamespace(TITLE="Broken", ARTIST="Somebody", cues=lambda: 1 / 0)
        with self.assertRaises(ZeroDivisionError):
            self.library.add("broken", broken)
        self.assertNotIn("broken", self.library.modules)


if __name__ == "__main__":
    unittest.main()
