"""The cherry family (shows/cherry.py): every look can be sent, moves, keeps its own colours, and is somewhere the
all-night set looks when it fills the gaps between its scenes."""

import unittest

from lightelf import art, show
from shows import cherry, icons, library, night

RED, GREEN, WHITE = art.COLORS["red"], art.COLORS["green"], art.COLORS["white"]


def family() -> list[library.Entry]:
    return library.find(tags={"cherry"})


class Looks(unittest.TestCase):
    def test_everything_in_the_module_is_in_the_library(self):
        ids = {e.id for e in family()}
        for name, (_, kind, *_rest) in {**cherry.LOOKS, **cherry.ARCS}.items():
            self.assertIn(f"{kind}:cherry_{name}", ids)
        for name in cherry.SET_PIECES:
            self.assertIn(f"scene:{name}", ids)
        self.assertLessEqual({"icon:cherry", "icon:cherry_heart"}, ids)
        self.assertGreaterEqual(len(ids), 16)
        self.assertGreaterEqual(len({e.energy for e in family()}), 5)             # something for every part of the night

    def test_every_look_builds_and_every_frame_fits_the_projector(self):
        for entry in family():
            cues = show.build(entry.cues(0.0))                                    # raises on a bad frame or an overlap
            frames = [c for c in cues if c.kind == show.FRAME]
            self.assertTrue(frames, entry.id)
            for cue in frames:
                self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET, cue.label)
                self.assertLessEqual(art.frame_bounds(cue.points), art.PROJECTOR_LIMIT, cue.label)
            for a, b in zip(cues, cues[1:]):                                      # never two commands close together
                self.assertGreaterEqual(b.at - a.at, 0.48, f"{entry.id}: {b.label}")

    def test_icons_fit_at_the_size_the_night_shows_them(self):
        for name in ("cherry", "cherry_heart"):
            for k in range(icons.ICONS[name].steps):
                points = icons.icon(name, k, icons.OWN_COLORS[name], size=260)
                self.assertLessEqual(art.frame_bounds(points), art.PROJECTOR_LIMIT, f"{name} {k}")

    def test_nothing_is_a_still_picture(self):
        """A look moves by itself (a firmware motion on its frame), or is a run of different frames, or both."""
        for entry in family():
            steps = [s for s in entry.steps() if s.points]
            moving = [s for s in steps if s.motion and any(s.motion.values())]
            distinct = {tuple(map(tuple, s.points)) for s in steps}
            self.assertTrue(moving, f"{entry.id} never moves")
            self.assertTrue(len(steps) == 1 or len(distinct) > 1, entry.id)
            if entry.kind in night.FILL_KINDS:                                    # the night holds its first frame for a minute
                self.assertEqual(len(steps), 1, entry.id)
                self.assertTrue(steps[0].motion, entry.id)
        for name, (factory, *_rest) in cherry.ARCS.items():
            lit = [s for s in factory() if s.points]
            self.assertGreaterEqual(len(lit), 3, name)
            self.assertTrue(lit[-1].motion, f"{name} ends on a still frame")

    def test_red_fruit_on_green_stalks_whatever_palette_is_asked_for(self):
        for entry in family():
            for step in entry.steps(colors=("blue", "white"), palette="ice"):
                if step.points:
                    colours = {p[2] for p in step.points if p[2]}
                    self.assertFalse(colours & {art.COLORS["blue"], art.COLORS["cyan"]}, f"{entry.id}: {step.label}")
            seen = {p[2] for s in entry.steps() if s.points for p in s.points}
            self.assertLessEqual({RED, GREEN}, seen, entry.id)

    def test_the_knot_looks_carry_the_mark(self):
        for id_ in ("geo:cherry_tied", "geo:cherry_orbit", "reel:cherry_tie", "scene:cherry_knot"):
            entry = library.get(id_)
            self.assertLessEqual({"brand", "knot"}, entry.tags, id_)
            self.assertIn(WHITE, {p[2] for p in entry.steps()[-1].points})
        steps = cherry.tie()                                                      # the mark arrives stroke by stroke
        sizes = [len(s.points) for s in steps]
        self.assertEqual(sizes, sorted(sizes))
        self.assertEqual(steps[-1].points, steps[-2].points)                     # then the finished frame starts to turn
        self.assertNotEqual(steps[-1].motion, steps[-2].motion)

    def test_an_arc_stretches_to_the_time_it_is_given(self):
        entry = library.get("reel:cherry_bomb")
        self.assertAlmostEqual(entry.seconds, 16.0)
        self.assertAlmostEqual(sum(c.hold for c in entry.cues(0, hold=24)), 24.0)
        self.assertTrue(any(c.kind == show.BLACKOUT for c in entry.cues(0)))      # the dark beat before it goes off


class InTheNight(unittest.TestCase):
    def test_the_night_can_pick_them(self):
        fill = [e for kind in night.FILL_KINDS for e in library.find(kind=kind, tags={"cherry"})]
        stings = library.find(kind=tuple(night.STING_SECONDS), tags={"sting", "cherry"}, exclude={"strobe"})
        self.assertGreaterEqual(len(fill), 8)
        self.assertGreaterEqual(len(stings), 6)
        items = {i.id: i for i in night.load_items()}
        for entry in fill + stings:
            self.assertIn(entry.id, items)
            self.assertEqual(items[entry.id].energy, entry.energy)
        self.assertGreaterEqual(len({e.energy for e in fill}), 5)

    def test_some_are_eligible_in_every_phase_but_the_run_in_to_midnight(self):
        plan = night.NightPlan()
        for phase in night.PHASES:
            lo, hi = phase.energy
            mine = [i for i in plan._eligible(phase, phase.start + 60) if "cherry" in i.tags and lo <= i.energy <= hi]
            if phase.name == "peak":                                              # festive: held back before the countdown
                self.assertEqual(mine, [])
            else:
                self.assertGreaterEqual(len(mine), 3, phase.name)

    def test_a_sting_plays_its_whole_arc(self):
        plan = night.NightPlan()
        phase = next(p for p in night.PHASES if p.name == "build")
        items = {i.id: i for i in night.load_items()}
        for id_, seconds in (("reel:cherry_drop", 16.0), ("beam:cherry_jackpot", 8.0)):
            plan.queue = []
            cues = [plan._sting(items[id_], phase)] + plan.queue
            self.assertEqual(len(cues), len(library.get(id_).steps()))
            self.assertAlmostEqual(sum(c.hold for c in cues), seconds)
            show.build(library.get(id_).cues(0, hold=seconds))
        plan.queue = []
        pair = [plan._sting(items["icon:cherry"], phase)] + plan.queue            # a pictogram keeps its colours there too
        self.assertEqual(len(pair), 3)
        self.assertLessEqual({p[2] for c in pair for p in c.points}, {0, RED, GREEN, WHITE})

    def test_they_stay_out_of_the_lite_song_shows(self):
        """Song shows recolour what they pick; these keep their colours, so the lite pools leave them alone."""
        from shows import lite
        for name in ("calm", "beam", "hit", "party_icon"):
            self.assertFalse([e.id for e in lite.pool(name) if "cherry" in e.tags], name)


if __name__ == "__main__":
    unittest.main()
