"""The hand scored Ghost Town cue sheet and the Light Elf send budget."""

import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import songs
from shows.tracks import ghost_town as g


class GhostTownTest(unittest.TestCase):
    def test_wire_frames_and_sections_without_lyric_file(self):
        self.assertIs(songs.load("ghost-town"), g)
        library = songs.Library(names=["ghost-town"], log=self.fail)
        live = library.shows["ghost-town"].cues
        self.assertTrue(all(c.commands and c.send_start < c.at for c in live))
        self.assertGreaterEqual(min(c.slack for c in live[1:]), 0.1)
        scored = g.score("")
        self.assertEqual(scored.missed, [])
        cues = show.build(show.chain(scored.cues))
        self.assertGreater(len(cues), 110)
        self.assertGreaterEqual(min(c.slack for c in cues[1:]), 0.1)
        self.assertTrue(all(0 <= c.at < g.DURATION for c in cues))
        for cue in cues:
            self.assertLessEqual(len(cue.points or []), 160)
            self.assertTrue(all(max(abs(p[0]), abs(p[1])) <= 340 for p in (cue.points or [])), cue.label)
            self.assertFalse(getattr(cue, "text", None))
            self.assertFalse(cue.cnf and cue.cnf[5])
        looks = {getattr(c, "look", "") for c in cues}
        self.assertGreaterEqual(sum(look.startswith("logo:knot") for look in looks), 4)
        self.assertGreaterEqual(len({c.line_look for c in cues if hasattr(c, "line_look")}), 8)
        for at, (look, until) in g.ANIMATIONS.items():
            c = next(c for c in cues if c.at == at)
            self.assertEqual(c.look, look)
            self.assertTrue(show.is_program(c))
            self.assertEqual(c.scenes[0].channels.get("size", 0), 0)
            self.assertTrue(2 * g.BAR <= until - at <= 4 * g.BAR)
        haze = [c for c in cues if g.bar(4) <= c.at < g.bar(12) - 1.12]
        self.assertTrue(haze)
        self.assertTrue(all(show.is_program(c) for c in haze))
        self.assertEqual(tuple(c.at for c in cues if getattr(c, "credit", False)), g.CREDIT_TIMES)

    def test_hit_sequence_grid_and_rainbow(self):
        self.assertAlmostEqual(g.bar(12), 35.732, delta=0.012)
        self.assertAlmostEqual(g.bar(28), 81.778, delta=0.012)
        self.assertAlmostEqual(g.bar(74), 214.161, delta=0.012)
        cues = show.build(g.cues(""))
        for n in g.ACCENTS:
            idx = next(i for i, c in enumerate(cues) if getattr(c, "accent", False) and c.at == g.bar(n))
            self.assertEqual(cues[idx - 1].kind, show.BLACKOUT)
            self.assertTrue(show.is_program(cues[idx]))
            self.assertLessEqual(cues[idx + 1].at - cues[idx].at, 2)
            self.assertIn(g.ROOF, cues[idx + 1].names)
        peak_cues = []
        for c in cues:
            drawn_colors = {p[2] for p in c.points or []} - {0}
            moving_rainbow = any(sc.channels.get("flow", 0) >= 192
                                for sc in getattr(c, "scenes", []))
            if len(drawn_colors) > 3 or moving_rainbow:
                self.assertGreaterEqual(c.at, g.bar(g.PEAK))
                self.assertLess(c.at, g.bar(82))
                peak_cues.append(c)
        self.assertTrue(peak_cues)
        self.assertTrue(any({p[2] for p in c.points or []} >= {art.COLORS[hue] for hue in g.SIX}
                            for c in peak_cues))

    def test_every_phrase_lands_on_its_scored_attack(self):
        score = g.score("")
        phrase_cues = {c.role: c for c in score.cues if getattr(c, "role", None)}
        self.assertEqual(len(phrase_cues), len(g.PHRASES))
        for entry, slot in zip(g.PHRASES, score.slots):
            t, _ = entry
            cue = phrase_cues[slot.role]
            self.assertAlmostEqual(cue.at, t, delta=0.005)
            if cue.kind == show.FRAME:
                self.assertAlmostEqual(cue.lands[0][0], t, delta=0.005)

    def test_both_private_sources_and_allowed_words(self):
        root = Path(__file__).resolve().parents[1]
        expected = root / "music/ghost-town-lyrics.txt"
        self.assertEqual(g.LYRICS_FILE, expected)
        download = Path.home() / "Downloads/songs/lyrics/Kanye West - Ghost Town.txt"
        sources = [p for p in (expected, download) if p.is_file()]
        if not sources:
            self.skipTest("private source page unavailable")
        self.assertEqual(g.lyrics_source(), expected.read_text() if expected.is_file() else "")
        for source in sources:
            with self.subTest(source=source.name):
                scored = g.score(source.read_text())
                self.assertTrue(all(slot.yours for slot in scored.slots))
                self.assertEqual(scored.missed, [])
                rendered = [c for c in show.build(show.chain(scored.cues)) if getattr(c, "text", None)]
                self.assertGreaterEqual(len(rendered), 6)
                held = [c for c in rendered if c.at in g.HELD_WORDS]
                self.assertEqual(len(held), len(g.HELD_WORDS))
                self.assertEqual(len({tuple(tuple(p) for p in c.points) for c in held}), len(held))
                for cue in rendered:
                    self.assertRegex(cue.text, r"^[a-z]{3,11}$")
                    self.assertNotIn(cue.text, re.findall(r"[a-z]+", cue.label.lower()))
        wrong_words = "\n".join("placeholder" for _ in g.PHRASES)
        self.assertFalse(any(getattr(c, "text", None) for c in g.cues(wrong_words)))


if __name__ == "__main__":
    unittest.main()
