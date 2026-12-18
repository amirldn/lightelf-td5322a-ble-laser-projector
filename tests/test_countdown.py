"""The NYE countdown: midnight lands exactly, nothing warm before it, and the beam looks keep the 120 BPM pulse."""

import unittest
from unittest import mock

from lightelf import art, show
from lightelf.program import MAX_SCENES
from shows import choreo, nye_countdown, reel

COOL_FRAME = {art.COLORS[c] for c in ("blue", "cyan", "purple", "white")} | {0}
COOL_PROGRAM = {choreo.WHITE, choreo.VIOLET, choreo.BLUE}


class CountdownTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenes = {}                      # cue id -> its Program scene list
        original = nye_countdown.program

        def program(at, label, scene, **live):
            cue = original(at, label, scene, **live)
            cls.scenes[id(cue)] = scene if isinstance(scene, list) else [scene]
            return cue

        with mock.patch.object(nye_countdown, "program", program):
            cls.cues = show.build(nye_countdown.cues())   # raises if any cue cannot be sent in time

    def at(self, t):
        return [c for c in self.cues if abs(c.at - t) < 1e-9]

    def test_spans_ten_to_midnight_to_four_past(self):
        self.assertEqual(self.cues[0].at, -600)
        self.assertLessEqual(self.cues[-1].at, 240)

    def test_midnight_lands_exactly_out_of_darkness(self):
        hit = self.at(0)
        self.assertEqual(len(hit), 1)
        self.assertEqual(hit[0].kind, show.FRAME)
        before = [c for c in self.cues if c.at < 0][-1]
        self.assertEqual(before.kind, show.BLACKOUT)
        self.assertGreaterEqual(-before.at, 0.4)             # a visible gap of darkness, not a flicker
        self.assertGreaterEqual(min(hit[0].slack, before.slack), 0.08)

    def test_one_digit_a_second(self):
        count = [c for c in self.cues if -10 <= c.at <= -1 and c.kind == show.FRAME]
        self.assertEqual([c.at for c in count], list(range(-10, 0)))
        self.assertEqual([c.label.split()[0] for c in count], [str(n) for n in range(10, 0, -1)])
        self.assertTrue(all(c.cnf is None for c in count[-3:]), "3-2-1 stand still")

    def test_no_new_year_before_midnight(self):
        for cue in self.cues:
            if cue.at < 0:
                self.assertNotIn("HAPPY", cue.label.upper(), cue.label)
                self.assertNotIn("2027", cue.label, cue.label)

    def test_only_cool_colours_before_midnight(self):
        for cue in self.cues:
            if cue.at >= 0:
                break
            self.assertIsNone(cue.effect, f"{cue.label}: built-ins come in their own colours")
            if cue.kind == show.FRAME:
                self.assertLessEqual({p[2] for p in cue.points}, COOL_FRAME, cue.label)
            for scene in self.scenes.get(id(cue), []):
                self.assertIn(scene.channels.get("color"), COOL_PROGRAM, cue.label)

    def test_colour_arrives_right_after_midnight(self):
        first = self.at(1)[0]
        self.assertGreaterEqual(len({p[2] for p in first.points} - {0}), 6)

    def test_beat_locked_lists_land_on_the_bar(self):
        locked = [c for c in self.cues if any(s.seconds in (0.2, 0.3, 0.5) for s in self.scenes.get(id(c), []))
                  and "iris" not in c.label and "Shells" not in c.label]
        self.assertGreaterEqual(len(locked), 15)
        for cue in locked:
            self.assertAlmostEqual(cue.at % reel.BAR, 0, places=6, msg=cue.label)

    def test_chained_lists_skip_the_mode_switch(self):
        for prev, cue in zip(self.cues, self.cues[1:]):
            if show.is_program(cue):
                self.assertEqual(len(cue.commands), 1 if show.is_program(prev) else 2, cue.label)
                self.assertEqual(len(show.standalone(cue)), 2)

    def test_never_a_parked_dot(self):
        for cue in self.cues:
            if cue.kind == show.FRAME:
                lit = [p for p in cue.points if p[2]]
                span = max(max(p[0] for p in lit) - min(p[0] for p in lit), max(p[1] for p in lit) - min(p[1] for p in lit))
                self.assertGreaterEqual(span, 60, cue.label)

    def test_the_beats_the_host_asked_to_keep(self):
        labels = " | ".join(c.label for c in self.cues)
        for needle in ("ARE YOU READY", nye_countdown.PARTY_NAME, "Rainbow 2027", "Claude", "False finale", "A-Knot"):
            self.assertIn(needle, labels)
        self.assertLess(next(c.at for c in self.cues if "ARE YOU READY" in c.label), -10)


class ReelTest(unittest.TestCase):
    def test_lists_keep_the_pulse(self):
        """Every beat-locked list is a whole number of bars, in tenths, and each beat starts on the half-second."""
        for name, (build, *_rest) in reel.SEQUENCES.items():
            scenes = build()
            self.assertLessEqual(len(scenes), MAX_SCENES, name)
            if name == "star_burst":         # a one-shot: one beat of growth, then beats
                continue
            order = scenes[1:] + scenes[:1]  # as played
            self.assertAlmostEqual(sum(s.seconds for s in order) % reel.BAR, 0, places=6, msg=name)
            t = 0.0
            for s in order:
                self.assertIn(round(t % reel.BEAT, 6), (0.0, 0.2), f"{name}: a step starts off the grid at {t}")
                t += s.seconds

    def test_restrained_looks_use_only_verified_cool_colours(self):
        for name, (build, _energy, tags, _note) in reel.SEQUENCES.items():
            if "reserved" not in tags:
                self.assertLessEqual({s.channels["color"] for s in build()}, COOL_PROGRAM, name)

    def test_frames_are_mirror_symmetric_and_cheap(self):
        for name in ("lattice", "lattice_dense", "curtain", "gate", "arcs", "radial_star"):
            points = reel.LOOKS[name][0]()
            self.assertLessEqual(len(points), 40, name)
            lit = {(p[0], p[1]) for p in points}
            self.assertEqual(lit, {(-x, y) for x, y in lit}, name)

    def test_the_midnight_star_is_eight_points(self):
        self.assertEqual(len(reel.star(8)), 8)

    def test_wall_show_keeps_the_mark_first_and_solid(self):
        for step in reel.wall_show():
            self.assertLessEqual(len(step.points), 120, step.label)   # ~100 points sits solid; 150 flickers
            self.assertEqual(step.points[:10], reel._mark()[:10], step.label)


if __name__ == "__main__":
    unittest.main()
