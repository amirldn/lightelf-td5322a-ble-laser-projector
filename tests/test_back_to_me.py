"""BACK TO ME uses a measured grid and picture fallbacks for its private lyric page."""

import hashlib
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import songs
from shows.tracks import back_to_me as track


def neutral_page() -> str:
    return "# Neutral test page\n\n" + "\n".join(
        f"Amber paper lantern along quiet garden path {n}" for n in range(track.PAGE_LINES)
    )


class BackToMe(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = neutral_page()
        cls.picture_cues = track.cues("")
        with patch.dict(track.APPROVED_ACCENTS, {("L4", 6): cls.fingerprint("path")}):
            cls.accent_cues = track.cues(cls.page)
            cls.accent_score = track.score(cls.page)

    @staticmethod
    def fingerprint(word):
        return hashlib.sha256(word.encode("ascii")).hexdigest()[:16]

    def test_grid_is_anchored_to_the_drums_and_return_points(self):
        self.assertAlmostEqual(track.BPM, 95.651, places=3)
        self.assertAlmostEqual(track.bar(0), 1.290, places=3)
        for bar, seconds in ((2, 6.308), (26, 66.527), (66, 166.892), (82, 207.038), (102, 257.220)):
            with self.subTest(bar=bar):
                self.assertAlmostEqual(track.bar(bar), seconds, delta=0.01)

    def test_filename_registration_matches_local_spotify_metadata(self):
        self.assertIs(songs.load("back-to-me"), track)
        library = songs.Library(["back-to-me"])
        state = SimpleNamespace(track_id="", title="BACK TO ME",
                                artist="¥$, Kanye West, Ty Dolla $ign", duration=295.472)
        self.assertEqual(library.name_for(state), "back-to-me")
        self.assertIsNotNone(library.find(state))

    def test_cues_build_with_send_margin_and_device_limits(self):
        for cues in (self.picture_cues, self.accent_cues):
            self.assertGreater(len(cues), 195)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for prev, cue in zip(cues, cues[1:]):
                self.assertGreaterEqual(cue.at - prev.at, 0.48, cue.label)
                self.assertGreaterEqual(cue.slack, 0.10, cue.label)
                if prev.kind == show.FRAME and cue.at - prev.at < 1.5 * track.BAR:
                    self.assertEqual(prev.cnf[5], 0, prev.label)

    def test_every_scored_line_has_a_cue_and_no_arrival_was_dropped(self):
        for score in (track.score(""), self.accent_score):
            self.assertEqual(score.missed, [])
            self.assertEqual(score.skipped, [])
            roles = {getattr(cue, "role", None) for cue in score.cues}
            self.assertEqual(roles - {None}, set(track.LINES))
            self.assertEqual(len(track.LINES) + len(track.UNSUNG), track.PAGE_LINES)
            for role in ("L2", "L10", "L22", "L32", "L47", "L55", "L72", "L82"):
                start = track.bar(*track.ONSETS[int(role[1:])][:2])
                self.assertTrue(any(getattr(c, "role", None) == role and abs(c.at - start) < 1e-6 for c in score.cues))

    def test_drop_hits_open_from_darkness(self):
        for n in track.DROPS:
            i = next(i for i, c in enumerate(self.accent_cues) if abs(c.at - track.bar(n)) < 1e-6)
            hit, prev = self.accent_cues[i], self.accent_cues[i - 1]
            self.assertTrue(show.is_program(hit))
            self.assertEqual(prev.kind, show.BLACKOUT)
            self.assertAlmostEqual(hit.at - prev.at, track.PEAK_BLACKOUT if n == track.PEAK else track.BLACKOUT)
            self.assertEqual(len(hit.commands), 2)
            self.assertGreaterEqual(len(hit.scenes), 4)
            self.assertGreaterEqual(self.accent_cues[i + 1].send_start - hit.at, .4)
            if n != track.PEAK:
                first = hit.scenes[1]
                self.assertNotEqual(first.group, "dots")
                self.assertFalse(any(first.channels.get(k) for k in ("size", "zoom", "draw")))

    def test_the_star_answers_do_not_take_over_the_paired_words(self):
        for n in (26, 34, 44, 50):
            self.assertTrue(any("shooting_star" in getattr(c, "names", ()) and track.bar(n) <= c.at < track.bar(n + 1)
                                for c in self.picture_cues))
        for beat in (2, 4):
            self.assertTrue(any(getattr(c, "role", None) == "L33" and c.at == track.bar(42, beat)
                                for c in self.picture_cues))

    def test_rainbow_stays_in_one_peak(self):
        wide_frames = []
        for cue in self.accent_cues:
            if cue.kind == show.FRAME and len({p[2] for p in cue.points if p[2]}) > 3:
                wide_frames.append(cue)
            if show.is_program(cue) and any(scene.channels.get("flow", 0) >= 128 for scene in cue.scenes):
                self.assertGreaterEqual(cue.at, track.bar(track.PEAK))
                self.assertLess(cue.at, track.bar(track.CREDIT_BAR))
        self.assertGreaterEqual(len(wide_frames), 6)
        self.assertTrue(all(track.bar(track.PEAK) <= c.at < track.bar(track.CREDIT_BAR) for c in wide_frames))

    def test_builtin_programs_and_haze_chapter(self):
        logos = {c.look for c in self.picture_cues if str(getattr(c, "look", "")).startswith("logo:")}
        self.assertGreaterEqual(len(logos), 4)
        for start, end in track.BUILTINS:
            chapter = [c for c in self.picture_cues if track.bar(start) <= c.at < track.bar(end)]
            self.assertEqual(len(chapter), 1)
            self.assertTrue(chapter[0].look.startswith("prog:"))
            self.assertEqual(chapter[0].scenes[0].group, "animation_a")
        start, end = track.HAZE_BARS
        self.assertGreaterEqual(end - start, 8)
        haze = [c for c in self.picture_cues if track.bar(start) <= c.at < track.bar(end)]
        self.assertTrue(all(not getattr(c, "names", ()) and not getattr(c, "text", None) for c in haze))

    def test_runtime_text_approval_and_picture_fallback(self):
        authored = [c for c in self.picture_cues if getattr(c, "text", None)]
        added = [c for c in self.accent_cues if getattr(c, "text", None) and c.text not in {a.text for a in authored}]
        self.assertEqual([(c.role, c.text) for c in added], [("L4", "PATH")])
        self.assertNotIn("path", added[0].label.lower())
        self.assertEqual(next(c for c in self.picture_cues if getattr(c, "role", None) == "L4").names, ("hourglass",))
        with patch.dict(track.APPROVED_ACCENTS, {("L4", 6): self.fingerprint("path")}):
            self.assertIsNone(track.key_word("Amber paper lantern along quiet garden hallway", "L4", 6))
            self.assertIsNone(track.key_word("Amber paper lantern along quiet garden pa'th", "L4", 6))
            self.assertIsNone(track.key_word("Amber paper lantern along quiet garden path", "L27", 6))

    def test_lyrics_source_is_private_and_loaded_at_runtime(self):
        expected = Path(track.__file__).resolve().parents[2] / "music" / "back-to-me-lyrics.txt"
        self.assertEqual(track.LYRICS_FILE, expected)
        if expected.is_file():
            self.assertTrue(track.lyrics_source())
            self.assertEqual(len(track.page_lines(track.lyrics_source())), track.PAGE_LINES)
            self.assertEqual(track.score().missed, [])
            self.assertGreater(len([cue for cue in track.cues() if getattr(cue, "box", None)]), 4)
        with tempfile.TemporaryDirectory() as directory:
            page = Path(directory) / "private-page.txt"
            with patch.object(track, "LYRICS_FILE", page):
                self.assertEqual(track.lyrics_source(), "")
                page.write_text(self.page)
                self.assertEqual(track.lyrics_source(), self.page)
                self.assertTrue(track.slots()[0][0].yours)
                self.assertNotIn("Amber", track.slot_report())

    def test_hook_and_credits_finish_the_story(self):
        four_titles = [c for c in self.picture_cues if getattr(c, "role", None) in track.TITLE_SPOTS
                       and getattr(c, "text", None) == track.TITLE]
        self.assertEqual(len({c.label for c in four_titles}), 4)
        outro = [getattr(c, "text", None) for c in self.picture_cues if c.at >= track.bar(track.CREDIT_BAR)]
        self.assertEqual(outro, [*track.CREDITS, track.TITLE, None])
        self.assertEqual(self.picture_cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.picture_cues[-1].at, track.DURATION)
