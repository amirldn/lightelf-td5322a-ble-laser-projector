"""The Letter Blue show (shows/tracks/letter_blue.py): it must fit the projector, stay on the song's measured grid,
never sit still or go dark outside a drop's blackout, put ONE whole frame on the wall for every moment that has to
be seen, give every sung line a picture on its first word, bring the letter back at every hit, keep the rainbow for
the peak, keep words it should not show off the wall, and thank the artists. The lyric tests use neutral
placeholder text (a page with no section headers, like the real one): the song's words are not in this repo."""

import hashlib
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion

try:
    from shows.tracks import letter_blue as song
except ImportError:                                  # while it is still a draft
    from shows.tracks import _draft_letter_blue as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 5) -> str:
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(40)])
OURS = song.cues(lyrics="")
SUNG = song.cues(lyrics=PAGE)
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = [f"intro {k}" for k in range(2)] + [f"break {k}" for k in range(11)] + ["outro 0"]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT


def colours(cue: show.Cue) -> set:
    return {p[2] for p in cue.points if p[2]}


def waits(points: list) -> int:
    count = run = 0
    lit = False
    for p in points:
        if p[2] == 0:
            run += 1
        else:
            count += lit and run >= 12
            run, lit = 0, True
    return count


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 120)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(song.score(PAGE).missed, [])
        self.assertEqual(song.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual(song.TITLE, "Letter Blue")


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """135.997 BPM from the kicks; the bass comes in on these bar lines."""
        self.assertAlmostEqual(song.BPM, 135.997, places=3)
        self.assertAlmostEqual(bar(0), 0.057, places=3)
        self.assertAlmostEqual(bar(16), 28.29, places=2)         # drop 1
        self.assertAlmostEqual(bar(72), 127.12, places=2)        # drop 2
        self.assertIn("RAINBOW", song.where(bar(song.PEAK) + 0.1))

    def test_beams_land_on_the_half_beat_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                halves = (cue.at - song.BAR0) / (BEAT / 2)
                self.assertAlmostEqual(halves, round(halves), places=3, msg=cue.label)


class Hardware(unittest.TestCase):
    def test_no_frame_is_timed_by_waits_inside_it(self):
        for cue in SUNG + OURS:
            if cue.kind == show.FRAME:
                self.assertEqual(waits(cue.points), 0, cue.label)

    def test_frames_are_far_enough_apart_to_be_seen_one_at_a_time(self):
        for cues in (SUNG, OURS):
            frames = [c for c in cues if c.kind == show.FRAME]
            for a, b in zip(frames, frames[1:]):
                self.assertGreaterEqual(b.at - a.at, 0.48, f"{a.label} -> {b.label}")

    def test_no_size_pulse_on_a_frame_that_is_gone_within_a_bar_and_a_half(self):
        for cues in (SUNG, OURS):
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.FRAME and a.cnf and b.at - a.at < 1.5 * BAR:
                    self.assertEqual(a.cnf[5], 0, a.label)


class Moves(unittest.TestCase):
    def test_nothing_holds_longer_than_two_bars_and_no_dark_holes(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)
                if a.kind == show.BLACKOUT and a is not cues[0]:
                    self.assertLessEqual(b.at - a.at, song.BLACKOUT + 1e-6, a.label)     # dark only as the lead into a hit

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar(self):
        for first, last in ((16, 38), (72, 94)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")


class Drops(unittest.TestCase):
    def test_every_drop_opens_with_a_whole_graphic_on_the_kick(self):
        for cues in (OURS, SUNG):
            shapes = set()
            for n, t in zip(song.DROPS, (28.293, 42.411, 127.119, 141.237, 162.414), strict=True):
                i = next(i for i, c in enumerate(cues) if abs(c.at - t) < .005)
                dark, hit, after = cues[i - 1:i + 2]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertAlmostEqual(hit.at - dark.at, song.SHORT_BLACKOUT if n == 92 else song.BLACKOUT)
                self.assertTrue(show.is_program(hit))
                self.assertEqual(len(hit.commands), 2)
                first = hit.scenes[1] if len(hit.scenes) > 1 else hit.scenes[0]
                shapes.add((first.group, first.picture))
                self.assertNotEqual(first.group, "dots")
                self.assertFalse(any(first.channels.get(k) for k in ("draw", "zoom", "size")))
                self.assertGreaterEqual(min(dark.slack, hit.slack, after.slack), .1)
                self.assertGreaterEqual(after.send_start - hit.at, .4)
            self.assertEqual(len(shapes), len(song.DROPS))

    def test_the_letter_follows_the_chase_and_carries_the_palette(self):
        for n, count in ((16, 2), (24, 3), (72, 3), (80, 6)):
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            chase, letter = SUNG[i + 1:i + 3]
            self.assertTrue(show.is_program(chase))
            self.assertAlmostEqual(letter.at, bar(n + 1, 1))
            self.assertIn("envelope", letter.names)
            self.assertGreaterEqual(len(colours(letter)), count)

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 9)


class Sung(unittest.TestCase):
    def test_unrelated_sheet_cannot_supply_words_even_as_a_renderer_override(self):
        opening = " ".join(PAGE.lower().split()[:8])
        with patch.object(song, "UNRELATED_OPENING", hashlib.sha256(opening.encode()).hexdigest()[:16]):
            table, notes = song.slots(PAGE)
            self.assertFalse(any(s.text for s in table))
            self.assertIn("unrelated", notes[0])
            self.assertEqual([c.commands for c in song.cues(PAGE)], [c.commands for c in OURS])

    def test_recorded_hook_landings(self):
        for at, title in [(96.24, "BLUE"), (97.23, "LETTER"), (104.29, "LETTER")]:
            cue = next(c for c in OURS if abs(c.at - at) < 0.02)
            self.assertEqual(cue.text, title)
            self.assertEqual(cue.lands, [(cue.at, len(cue.points) - 1, "whole")])

    def test_the_page_is_dealt_out_in_order_and_the_unsung_rest_is_noted(self):
        table, notes = song.slots(PAGE)
        self.assertEqual(TABLE["intro 0"].text, line(0))
        self.assertEqual(TABLE["break 0"].text, line(2))
        self.assertEqual(TABLE["outro 0"].text, line(13))
        self.assertEqual(len(notes), 40 - len(LINES))

    def test_every_sung_line_gets_a_picture_whole_on_its_first_word(self):
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                onset = bar(slot.bar)
                first = min(mine, key=lambda c: c.at)
                self.assertTrue(first.names, role)
                self.assertAlmostEqual(first.at, onset, delta=0.01, msg=role)
                for cue in mine:
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_lines_are_where_they_were_measured(self):
        def lands(role):
            return [(round((c.at - song.BAR0) / BEAT, 2), c.names) for c in SUNG if getattr(c, "role", None) == role]
        self.assertEqual(lands("intro 0")[0], (31.75, ("envelope",)))
        self.assertEqual(lands("break 1")[:2], [(173.5, ("stopwatch",)), (175.5, ("broken heart",))])
        self.assertEqual(lands("break 7")[1], (226.5, ("sun",)))
        self.assertEqual(lands("outro 0")[0], (380.5, ("envelope",)))

    def test_every_chop_in_the_drops_is_a_picture(self):
        for n, b in song.CHOPS["drop"] + song.CHOPS["alone"]:
            cue = next((c for c in SUNG if c.kind == show.FRAME and abs(c.at - bar(n, b)) < 1e-6), None)
            self.assertIsNotNone(cue, f"bar {n} beat {b}")
            self.assertTrue(cue.names, cue.label)

    def test_the_title_comes_back_nine_times_never_the_same_way(self):
        mine = [c for c in OURS if getattr(c, "text", None) in song.OWN_WORDS]
        self.assertEqual(len(mine), 9)
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in mine}
        self.assertEqual(len(looks), 9)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        target = song.key_word(TABLE["break 3"].text)
        shown = [c.text for c in SUNG if getattr(c, "text", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("candle" in c.names for c in cues if getattr(c, "role", None) == "break 3"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 70)
        self.assertGreater(len(pictures), 4 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("1:13.4", report)                 # the break's first line
        for word in NATO:
            self.assertNotIn(word, report.lower())


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.WORDS)
        for text in song.CREDITS:
            ok |= set(text.split())
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        for text in texts:
            for w in re.findall(r"[A-Z0-9]+", text.upper()):
                self.assertIn(w, ok, text)

    def test_the_artists_then_the_title_are_thanked_before_the_final_blackout_and_can_be_read(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.4 * BAR, cue.text)
            title = cues[-2]
            self.assertEqual(title.text, "LETTER BLUE")
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)


class Pictures(unittest.TestCase):
    def test_the_new_pictures_are_shared_and_small(self):
        for name, made in song.NEW.items():
            self.assertIs(icons.ICONS[name], made)
            for k in range(made.steps):
                points = icons.icon(name, k)
                self.assertLessEqual(len(points), 60, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(points), 340, f"{name} {k}")


if __name__ == "__main__":
    unittest.main()
