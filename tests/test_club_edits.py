import unittest

from lightelf import art, show
from shows import icons, library, motion, songs


# Local-edition transients and exposed phrase entrances, in song seconds.
TIMINGS = {
    "backoutsideboyz-esentrik-edit": (
        (13.572, 47.375, 67.657, 99.770, 121.742, 140.330),
        (3.855, 10.612, 36.037, 95.121, 180.965),
        (96, 104),
    ),
    "sticky-esentrik-edit": (
        (13.764, 135.906),
        (.819, 7.676, 53.621, 94.761, 172.254),
        (88, 96),
    ),
    "lost-souls": (
        (10.716, 122.717),
        (8.014, 41.424, 116.094, 120.767),
        (72, 80),
    ),
    "too-much-bootleg": (
        (30.250, 74.136, 123.530, 183.850, 227.736, 277.130),
        (19.598, 25.021, 64.022, 173.198, 178.622, 217.622),
        (36, 44),
    ),
    "pink-hotel-lobby": (
        (7.581, 52.587, 112.582, 127.570),
        (.672, 2.566, 4.422, 15.437, 82.582),
        (52, 60),
    ),
}


class ClubEditsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = songs.Library(TIMINGS, log=lambda _: None)

    def test_registry_replays_the_authored_chart_without_lyric_input(self):
        self.assertEqual(set(self.registry.shows), set(TIMINGS))
        for slug, module in self.registry.modules.items():
            with self.subTest(slug=slug):
                self.assertEqual(module.AUDIO, f"music/{slug}.mp3")
                cues = self.registry.shows[slug].cues
                self.assertEqual([(c.at, c.commands, c.label) for c in cues],
                                 [(c.at, c.commands, c.label) for c in module.cues("Unused input")])
                self.assertEqual(module.score().missed, [])
                credits = [c.text for c in cues if c.at >= module.bar(module.CREDITS_BAR) and getattr(c, "text", None)]
                self.assertIn(credits, ([module.ARTIST], module.CREDITS))
                self.assertEqual(cues[-1].kind, show.BLACKOUT)
                self.assertGreater(cues[-1].at - cues[-2].at, 2)
                self.assertLess(cues[-1].at, module.DURATION)

    def test_frame_and_wire_limits(self):
        for slug, song in self.registry.shows.items():
            with self.subTest(slug=slug):
                for cue in song.cues[1:]:
                    self.assertGreaterEqual(cue.slack, .10, cue.label)
                for cue in song.cues:
                    with self.subTest(cue=cue.label):
                        self.assertLessEqual(len(cue.points or ()), 160)
                        self.assertLessEqual(art.frame_bounds(cue.points or []), 340)
                        if cue.kind == show.FRAME:
                            self.assertEqual(cue.cnf[5], 0)
                        look = getattr(cue, "look", "")
                        if look:
                            library.get(look)
                        if look.startswith("icon:"):
                            icon = look.removeprefix("icon:")
                            for step in range(icons.ICONS[icon].steps):
                                self.assertLessEqual(art.frame_bounds(icons.icon(icon, step, size=300)), 375)

    def test_audio_anchors_and_single_prism(self):
        for slug, (kick_times, text_times, _) in TIMINGS.items():
            with self.subTest(slug=slug):
                module = self.registry.modules[slug]
                cues = self.registry.shows[slug].cues
                self.assertEqual(tuple(c.at for c in cues if hasattr(c, "sample")), text_times)
                impacts = [(prev, cue) for prev, cue in zip(cues, cues[1:]) if hasattr(cue, "bass_hit")]
                self.assertEqual(tuple(c.at for _, c in impacts), kick_times)
                for prev, cue in impacts:
                    self.assertEqual(prev.kind, show.BLACKOUT)
                    self.assertTrue(show.is_program(cue))
                    self.assertAlmostEqual(cue.at - prev.at, .99)
                prism, = [c for c in cues if getattr(c, "rainbow", False)]
                self.assertEqual(prism.at, module.bar(module.PEAK, 2))
                self.assertEqual({s.channels["color"] for s in prism.scenes}, set(motion.RAINBOW[:6]))

    def test_independent_motifs_and_eight_bars_of_aerial_beams(self):
        for slug, (_, _, (first, last)) in TIMINGS.items():
            with self.subTest(slug=slug):
                module = self.registry.modules[slug]
                cues = self.registry.shows[slug].cues
                looks = {getattr(c, "look", "") for c in cues}
                self.assertGreaterEqual(sum(k.startswith("logo:") for k in looks), 4)
                self.assertGreaterEqual(sum(k.startswith("beam:") for k in looks), 8)
                native = [c for c in cues if c.id.startswith("prog:")]
                self.assertEqual(len(native), 2)
                for cue, (start, stop) in zip(native, module.BUILTINS):
                    self.assertEqual(cue.at, module.bar(start))
                    self.assertAlmostEqual(cue.hold, (stop - start) * module.BAR)
                haze = [c for c in cues if module.bar(first) <= c.at < module.bar(last)]
                self.assertGreaterEqual(sum(show.is_program(c) for c in haze), 8)
                self.assertTrue(all(c.kind != show.FRAME for c in haze))
