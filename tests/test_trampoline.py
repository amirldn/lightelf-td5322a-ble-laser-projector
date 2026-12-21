"""Offline checks for the half-time Trampoline score."""

import math
import statistics
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import trampoline as song

PAGE = "\n".join(["unrelated pasted line"] * 41)
OURS = song.cues(lyrics="")
SUNG = song.cues(lyrics=PAGE)
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT


def waits(points: list) -> int:
    """Blanked waits between the lit parts of a frame (12 points or more: a tenth of a second)."""
    count = run = 0
    lit = False
    for p in points:
        if p[2] == 0:
            run += 1
        else:
            count += lit and run >= 12
            run, lit = 0, True
    return count


def at(cues, n, beat=0.0, tol=0.02):
    return [c for c in cues if abs(c.at - bar(n, beat)) < tol and c.kind == show.FRAME]


def rays(cue) -> int:
    """Beams in a frame springing up from the trampoline's two ends (the motif's light)."""
    return sum(1 for a, b in zip(cue.points, cue.points[1:])
               if b[2] and abs(abs(a[0]) - 215) < 3 and abs(a[1] + 195) < 3 and math.dist(a[:2], b[:2]) > 100)


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertLess(len(cues), 65)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_every_send_has_a_tenth_of_a_second_to_spare(self):
        for cues in (OURS, SUNG):
            for cue in cues[1:]:
                self.assertGreaterEqual(cue.slack, 0.1 - 1e-6, cue.label)

    def test_it_ends_dark_as_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(SUNG[-1].at, bar(song.END), places=3)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("trampoline", "piri, t.o"))

    def test_its_pictures_are_in_the_shared_kit(self):
        self.assertEqual(set(song.MINE), {"trampoline", "burning_tree", "ice_cube", "gold_bar"})
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)
                self.assertLessEqual(max(abs(v) for _, stroke in icons.ICONS[name].draw(k) for p in stroke for v in p), 100, name)

    def test_the_pictures_it_borrows_are_there_or_stand_ins_are(self):
        song._kit()
        for name, stand_in in song.BORROWED.items():
            self.assertIn(name, icons.ICONS, name)
            self.assertIn(stand_in, icons.ICONS, stand_in)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """168 BPM (the analyser's 112 is two thirds of it); the beat comes in, drops, stops and comes back on these
        bar lines."""
        self.assertAlmostEqual(song.BPM, 168.0, places=2)
        self.assertAlmostEqual(bar(0), 0.009, places=3)
        self.assertAlmostEqual(bar(2), 2.87, places=1)            # the beat comes in
        self.assertAlmostEqual(bar(34), 48.58, places=1)          # drop 1
        self.assertAlmostEqual(bar(78), 111.4, places=1)          # the beat stops: the break
        self.assertAlmostEqual(bar(86), 122.87, places=1)         # drop 2
        self.assertAlmostEqual(bar(song.END), 168.6, places=1)
        self.assertIn("RAINBOW", song.where(bar(86) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - song.BAR0) / (BEAT / 10)
                self.assertAlmostEqual(tenths, round(tenths), places=3, msg=cue.label)


class Hardware(unittest.TestCase):
    """What the real laser taught."""

    def test_no_frame_is_timed_by_waits_inside_it(self):
        for cue in SUNG + OURS:
            if cue.kind == show.FRAME:
                self.assertEqual(waits(cue.points), 0, cue.label)


    def test_one_look_per_felt_measure_with_room_for_vocal_pickups(self):
        self.assertEqual(song.FELT_BPM, 84)
        holds = [b.at - a.at for a, b in zip(OURS, OURS[1:])]
        self.assertAlmostEqual(statistics.median(holds), 240 / song.FELT_BPM)
        self.assertGreater(min(holds), 1.9)
        self.assertLess(max(holds), 6.25 * 60 / song.FELT_BPM)
        for a, b in zip(OURS, OURS[1:]):
            self.assertGreater(b.send_start - a.at, 1.2, a.label)

    def test_no_internal_cuts_strobes_or_fast_turns(self):
        for cue in OURS[:-1]:
            if show.is_program(cue):
                self.assertEqual(len(cue.scenes), 1)
                scene = cue.scenes[0]
                self.assertIn(scene.group, {"arcs", "lines"})
                self.assertEqual(set(scene.channels), {"rotate", "color"})
                self.assertTrue(128 <= scene.channels["rotate"] <= 142)
            else:
                self.assertEqual(cue.kind, show.FRAME)
                self.assertFalse(any(cue.cnf[5:11]))
                self.assertTrue(0 < cue.cnf[11] <= (52 if cue.text else 100))

    def test_drops_open_on_the_kick_and_keep_the_half_time_pulse(self):
        for n in song.DROPS:
            drop = [c for c in OURS if bar(n) <= c.at < bar(n + 16)]
            self.assertEqual(drop[0].at, bar(n))
            self.assertTrue(show.is_program(drop[0]))
            self.assertEqual(len(drop), 8)
            self.assertGreaterEqual(min(b.at - a.at for a, b in zip(drop, drop[1:])), 1.9)

    def test_jump_grows_and_lands(self):
        frames = [at(OURS, n)[0] for n in (0, 36, 42, 88, 110)]
        self.assertEqual([rays(c) for c in frames], [4, 8, 12, 20, 24])
        self.assertEqual(frames[-1].names, ("trampoline",))

    def test_full_spectrum_is_saved_for_the_second_drop(self):
        rainbow = [c for c in OURS if (c.kind == show.FRAME and len({p[2] for p in c.points if p[2]}) >= 6)
                   or (show.is_program(c) and c.scenes[0].channels["color"] == motion.OWN)]
        self.assertTrue(rainbow)
        self.assertTrue(all(bar(song.PEAK) <= c.at < bar(song.AFTER) for c in rainbow))


class Vocals(unittest.TestCase):
    def test_unrelated_page_cannot_override_the_recording(self):
        self.assertEqual([c.commands for c in OURS], [c.commands for c in SUNG])
        self.assertNotIn("unrelated", song.slot_report(PAGE))

    def test_complete_captions_land_at_the_audible_word(self):
        # Seconds from listening to slowed clips with a click track.
        expected = [5.67, 9.61, 21.37, 26.95, 73.04, 115.15, 117.12, 147.30, 150.15, 153.01, 165.91]
        captions = [c for c in OURS if getattr(c, "text", None) and c.label != "credit"]
        self.assertEqual(len(captions), len(expected))
        for cue, onset in zip(captions, expected):
            self.assertAlmostEqual(cue.at, onset, delta=0.04)
            self.assertEqual(cue.lands, [(cue.at, len(cue.points) - 1, "whole")])
            self.assertEqual(len(cue.text.split()), 1)

    def test_title_echoes_and_credits(self):
        titles = [round(c.at, 2) for c in OURS if getattr(c, "text", None) == song.TITLE_WORD]
        self.assertEqual(titles, [5.67, 73.04, 165.91])
        self.assertEqual([c.text for c in OURS[-4:-1]], [*song.CREDITS, song.TITLE_WORD])
