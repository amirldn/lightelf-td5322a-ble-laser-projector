"""The look library: everything reusable is registered, every entry builds cues the projector can take, the ids
are unique and do not change under the shows that use them, and the shows can draw from it."""

import random
import unittest
from pathlib import Path

from lightelf import art, show
from lightelf.program import MAX_SCENES, scenes_command
from shows import beams, choreo, geometry, icons, library, motion, night, reel, scenes

IDS = Path(__file__).with_name("library_ids.txt")


class Registry(unittest.TestCase):
    def test_glary_dove_is_out_of_rotation(self):
        self.assertNotIn("prog:animation_a:37", library.LIBRARY)
        self.assertNotIn("prog:animation_a:37", {item.id for item in night.load_items()})
        for name, (build, *_) in choreo.SEQUENCES.items():
            self.assertNotIn(("animation_a", 37), [(s.group, s.picture) for s in build()], name)

    def test_everything_reusable_is_registered(self):
        sources = {"icon": icons.ICONS, "beam": motion.PATTERNS, "text": motion.STYLES, "haze": beams.LOOKS,
                   "geo": geometry.LOOKS, "seq": choreo.SEQUENCES, "scene": scenes.SCENES}
        for kind, table in sources.items():
            for name in table:
                self.assertIn(f"{kind}:{name}", library.LIBRARY)
        for name in list(reel.SEQUENCES) + list(reel.LOOKS):
            self.assertIn(f"reel:{name}", library.LIBRARY)
        for extra in ("beam:take_away", "text:spell", "fx:double_vision", "fx:busy", "fx:strobe", "fx:rainbow", "scene:logo_sting"):
            self.assertIn(extra, library.LIBRARY)
        self.assertEqual(sum(library.counts().values()), len(library.LIBRARY))

    def test_ids_are_unique_well_formed_and_stable(self):
        ids = library.ids()
        self.assertEqual(len(ids), len(set(ids)))
        for id_, entry in library.LIBRARY.items():
            kind, _, name = id_.partition(":")
            self.assertEqual((entry.id, entry.kind), (id_, kind))
            self.assertIn(kind, library.KINDS)
            self.assertRegex(name, r"^[a-z0-9_:]+$", id_)
            self.assertTrue(entry.note and 1 <= entry.energy <= 5, id_)
        known, shared = IDS.read_text().split(), library.ids(shared_only=True)
        self.assertEqual([i for i in known if i not in ids], [], "ids shows may use have gone: bring them back")
        self.assertEqual([i for i in shared if i not in known], [],
                         "new looks: run `python -m tools.library ids --write` to add them to the snapshot")

    def test_every_entry_builds_cues_the_projector_can_take(self):
        for entry in library.LIBRARY.values():
            cues = show.build(entry.cues(0.0))                       # raises on a frame that cannot be sent, or an overlap
            self.assertTrue(cues, entry.id)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET, entry.id)
                    self.assertLessEqual(art.frame_bounds(cue.points), art.PROJECTOR_LIMIT, entry.id)
                    self.assertTrue(any(p[2] for p in cue.points), entry.id)
                elif cue.kind == show.BUILTIN:
                    self.assertTrue(1 <= len(cue.scenes) <= MAX_SCENES, entry.id)
                    scenes_command(cue.scenes)
                if cue.kind != show.BLACKOUT:
                    self.assertEqual((cue.id, cue.look, cue.energy), (entry.id, entry.id, entry.energy))
            self.assertTrue(entry.tags & {"frame", "program"}, entry.id)
            self.assertTrue(entry.animates, entry.id)

    def test_looks_take_colours_text_a_tempo_and_a_hold(self):
        red = library.get("haze:fan_swing").cues(0, colors=("red",))[0]
        self.assertEqual({p[2] for p in red.points if p[2]}, {art.COLORS["red"]})
        two = library.get("icon:heart").steps(colors=("red", "white"), beats=4, grid=motion.Grid(135))
        self.assertEqual(len(two), 2)
        self.assertAlmostEqual(sum(s.hold for s in two), 4 * 60 / 135)
        lattice = library.get("beam:lattice").steps(grid=motion.Grid(135), colors=("red", "white"), k=1)[0]
        self.assertAlmostEqual(sum(s.seconds for s in lattice.scenes), 4 * 60 / 135, delta=0.06)
        self.assertIn(motion.RED, {s.channels.get("color") for s in lattice.scenes})
        hello, laser = (library.get("text:pulse").steps(text=t)[0].points for t in ("HELLO", "LASER"))
        self.assertNotEqual(hello, laser)
        self.assertNotEqual(library.get("text:pulse").steps(text="HI", colors="fire")[0].points,
                            library.get("text:pulse").steps(text="HI", colors=("cyan",))[0].points)
        held = library.get("scene:haze_sweep").cues(100.0, hold=20)
        self.assertEqual(held[0].at, 100.0)
        self.assertAlmostEqual(sum(c.hold for c in held), 20)
        double = library.get("fx:double_vision").steps(on="icon:heart")[0]
        self.assertEqual(len(double.points), 2 * len(library.get("icon:heart").steps()[0].points))
        self.assertIn("strobe", library.get("fx:strobe").tags)

    def test_lookups(self):
        self.assertTrue(all(e.kind == "icon" and "party" in e.tags for e in library.find(kind="icon", tags={"party"})))
        self.assertTrue(all(3 <= e.energy <= 5 for e in library.find(kind=("beam", "haze"), energy=(3, 5))))
        self.assertFalse([e for e in library.find(exclude={"vendor"}) if e.groups - library.GEOMETRIC_GROUPS])
        self.assertEqual(library.pick(7, kind="geo").id, library.pick(7, kind="geo").id)
        self.assertGreater(len({library.pick(seed, kind="geo").id for seed in range(30)}), 8)
        rng, seen, party = random.Random(1), [], library.find(kind="icon", tags={"party"})
        for _ in party:                                              # nothing repeats until all have been out
            seen.append(library.pick(rng, kind="icon", tags={"party"}, avoid=seen).id)
        self.assertEqual(sorted(seen), sorted(e.id for e in party))
        self.assertEqual(library.pick(3, kind="seq", near=5, energy=(5, 5)).energy, 5)
        with self.assertRaises(LookupError):
            library.pick(1, kind="icon", tags={"no-such-tag"})
        with self.assertRaisesRegex(KeyError, "icon:heart"):
            library.get("heart")


class InTheShows(unittest.TestCase):
    def test_a_score_places_a_look_by_id_on_a_bar(self):
        grid = motion.Grid(120)
        s = motion.Score(grid, lambda n, beat=0: 2.0 * n + 0.5 * beat)
        s.look(4, "beam:lattice", colors=("blue", "white"))
        s.look(6, "icon:heart", beats=4, colors=("red", "white"))
        s.look(8, "text:pulse", beats=4, text="HELLO")
        s.look(10, "fx:strobe", on="beam:cross_click", beats=2, beat=2)
        built = show.build(show.chain(s.cues))
        self.assertEqual([c.at for c in built], [8.0, 12.0, 13.0, 16.0, 21.0])
        self.assertEqual([c.look for c in built], ["beam:lattice", "icon:heart", "icon:heart", "text:pulse", "fx:strobe"])
        self.assertEqual(built[3].text, "HELLO")
        self.assertNotIn("HELLO", built[3].label)                   # the words stay out of the label
        self.assertTrue(built[0].scenes and motion.moves(built[0].scenes))

    def test_the_night_fills_from_the_library(self):
        items = {i.id: i for i in night.load_items()}
        ours = [i for i in items if not i.startswith("prog:")]
        self.assertTrue(ours)
        for id_ in ours:
            self.assertEqual(items[id_].energy, library.get(id_).energy)
        stings = [i for i in items.values() if "sting" in i.tags]
        self.assertEqual({i.id.partition(":")[0] for i in stings}, {"icon", "beam", "reel"})
        self.assertFalse([i.id for i in stings if "strobe" in library.get(i.id).tags])         # no flashing in the fill
        self.assertTrue(all("party" in library.get(i.id).tags for i in stings if i.id.startswith("icon:")))
        plan = night.NightPlan()
        phase = next(p for p in night.PHASES if p.name == "peak")
        first = plan._sting(items["icon:heart"], phase)
        cues = [first] + plan.queue
        self.assertEqual(len(cues), 3)
        self.assertTrue(all(c.id == "icon:heart" and c.hold == 4.0 for c in cues))
        show.build(cues)
        self.assertEqual(plan._sting(items["reel:scissor"], phase).hold, 16.0)
        for item in items.values():
            self.assertIsNone(plan._item_cue(item, phase, phase.start, hold=25).effect, item.id)


if __name__ == "__main__":
    unittest.main()
