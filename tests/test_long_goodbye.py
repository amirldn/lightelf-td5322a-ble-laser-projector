"""The Long Goodbye show (shows/tracks/long_goodbye.py): it must fit the projector, stay on the song's measured
grid, never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits
inside a frame, no size pulse on a frame that is gone within a bar and a half), give every sung line a picture on
its measured onset, bring the battery motif back on every drop, keep the rainbow for the peak, never show the
returning line the same way twice, and thank the artists. The lyric tests use neutral placeholder text shaped like
the pasted lyrics page (26 lines, no section headers): the song's words are not in this repo."""

import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import long_goodbye as lg

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 5) -> str:
    """Placeholder line n: `words` words, each line its own (so a test can tell them apart)."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(26)])
OURS = lg.cues(lyrics="")
SUNG = lg.cues(lyrics=PAGE)
TABLE = {s.role: s for s in lg.slots(PAGE)[0]}
LINES = [s.role for s in lg.slots("")[0]]
bar, BAR, BEAT = lg.bar, lg.BAR, lg.BEAT


def colours(cue: show.Cue) -> set:
    return {p[2] for p in cue.points if p[2]}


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


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 140)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_every_send_has_slack(self):
        for cues in (OURS, SUNG):
            for cue in cues:
                if cue.slack is not None:
                    self.assertGreaterEqual(cue.slack, 0.09, cue.label)

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(lg.score(PAGE).missed, [])
        self.assertEqual(lg.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, lg.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(lg, name), name)
        self.assertEqual((lg.TITLE, lg.ARTIST), ("Long Goodbye", "MPH, Nathan Nicholson"))


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """135 BPM, the kick's attack 16 ms before the analysis's grid; the bass comes in on bars 40 and 88."""
        self.assertAlmostEqual(lg.BPM, 135.0)
        self.assertAlmostEqual(bar(0), 0.912, places=3)
        self.assertAlmostEqual(bar(40), 72.02, places=2)
        self.assertAlmostEqual(bar(88), 157.36, places=2)
        self.assertAlmostEqual(bar(120), 214.25, delta=0.1)          # the song is 120 bars
        self.assertIn("DROP 1", lg.where(bar(40) + 0.1))
        self.assertIn("PEAK", lg.where(bar(104) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - lg.BAR0) / (BEAT / 10)
                self.assertAlmostEqual(tenths, round(tenths), places=3, msg=cue.label)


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
    def test_the_wall_is_never_dark_or_still_for_long(self):
        """Outside the blackouts before the drops and the end, something new lands at least every two bars."""
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                if getattr(a, "text", None) in lg.CREDITS:          # a credit stays up long enough to be read
                    continue
                self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)
            darks = [c for c in cues if c.kind == show.BLACKOUT]
            for dark in darks[:-1]:
                nxt = cues[cues.index(dark) + 1]
                self.assertLess(nxt.at - dark.at, 1.6, dark.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_half(self):
        for first, last in ((40, 71), (88, 112)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.6 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")

    def test_the_energy_arc_climbs_to_the_peak(self):
        """More cues a bar in drop 2 than drop 1, and more in the drops than in the verse."""
        rate = lambda a, b: sum(bar(a) <= c.at < bar(b) for c in SUNG) / (b - a)
        self.assertGreater(rate(40, 72), rate(0, 16))
        self.assertGreaterEqual(rate(88, 112), rate(40, 72))


class Drops(unittest.TestCase):
    def test_the_star_hits_the_kick_before_the_battery_traces_in(self):
        for cues in (SUNG, OURS):
            for n in lg.DROPS:
                t = bar(n, 1 if n == 56 else 0)
                i = next(i for i, c in enumerate(cues) if abs(c.at - t) < 1e-6)
                self.assertTrue(show.is_program(cues[i]))
                self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                self.assertAlmostEqual(t - cues[i - 1].at, 1.05)
                self.assertEqual(cues[i + 1].names, ("battery", "star"))
                self.assertGreaterEqual(cues[i + 1].send_start - t, 0.39)

    def test_the_motif_escalates(self):
        """Green and white with 24 beams; then gold; then charging, 30 beams; then every colour at the peak."""
        hits = [next(c for c in SUNG if c.kind == show.FRAME and abs(c.at - bar(n, 3.5 if n == 56 else 3)) < 1e-6) for n in lg.DROPS]
        sizes = [len(colours(c)) for c in hits]
        self.assertEqual(sizes[-1], 6)
        self.assertTrue(all(s <= 3 for s in sizes[:-1]))
        self.assertEqual(len({tuple(sorted(colours(c))) for c in hits}), 4)

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(lg.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 5)


class Sung(unittest.TestCase):
    def test_opening_captions_land_on_the_recorded_words(self):
        # Isolated clips from the opening verse, in seconds.
        expected = {"verse 1": 5.36, "verse 2": 11.09, "verse 5": 21.76}
        for role, onset in expected.items():
            cue = next(c for c in SUNG if getattr(c, "role", None) == role and c.text)
            self.assertAlmostEqual(cue.at, onset, delta=0.03, msg=role)

    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = lg.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len(table), 26)
        self.assertEqual(TABLE["verse 0"].text, line(0))
        self.assertEqual(TABLE["held 0"].text, line(8))
        self.assertEqual(TABLE["drop 0"].text, line(13))
        self.assertEqual(TABLE["last 0"].text, line(25))

    def test_the_real_page_fits_too_if_it_is_here(self):
        if lg.LYRICS_FILE.is_file():
            self.assertEqual(lg.slots()[1], [])

    def test_every_sung_line_gets_a_picture_on_its_measured_onset(self):
        """With the page and without it: every line has a frame of its own whole on its onset (the first within a
        tenth of a beat of it, unless the line is sung into a drop, which the star burst scores), all of them while
        it is sung, each frame one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in lg.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(all(c.names or c.text for c in mine), role)
                onset = bar(slot.bar)
                first = min(c.at for c in mine)
                into_drop = any(abs(first - bar(n)) < 1e-6 for n in lg.DROPS)
                self.assertLessEqual(first - onset, (1.0 if into_drop else 0.1) * BAR, role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 0.6) * BEAT, role)
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (beat in the bar, pictures) of some lines."""
        def lands(role):
            return [(round((c.at - lg.BAR0) / BEAT % 4, 2), c.names) for c in SUNG if getattr(c, "role", None) == role]
        self.assertEqual(lands("verse 0"), [(2, ("hourglass",)), (0.8, ("cracked heart",))])
        self.assertEqual(lands("verse 3"), [(1.79, ("rocket",)), (0.3, ("battery",)), (2.3, ("battery",))])
        self.assertEqual(lands("drop 0"), [(3.32, ("hourglass",)), (2.0, ("cracked heart",))])
        self.assertEqual(lands("breakdown 5"), [(0.0, ("star",))])

    def test_the_returning_line_never_looks_the_same_twice(self):
        roles = ("verse 2", "verse 5", "verse 7", "drop 2", "drop 5", "breakdown 0", "breakdown 1", "last 0")
        goodbyes = [c for c in SUNG if "its last word" in c.label and (getattr(c, "role", None) in roles or c.label.startswith("Peak"))]
        self.assertEqual(len(goodbyes), 8)
        self.assertEqual({c.text for c in goodbyes}, {lg.key_word(TABLE[r].text) for r in roles})
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), c.names) for c in goodbyes}
        self.assertEqual(len(looks), 8)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in lg.OWN_WORDS + lg.CREDITS]
        self.assertGreaterEqual(len(mine), 10)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_look_alike_letters_from_other_alphabets_are_read_as_latin(self):
        self.assertEqual(lg.key_word("alpha brav\u043e"), "BRAVO")          # a Cyrillic o at the end
        self.assertEqual(lg.long_word("x \u0441harlie"), "CHARLIE")

    def test_the_chant_shows_the_word_its_line_hammers(self):
        self.assertEqual(lg.hammered("alpha bravo bravo bravo, yankee"), "BRAVO")
        self.assertEqual(lg.hammered("alpha bravo charlie"), "CHARLIE")

    def test_blocked_words_stay_off_the_wall(self):
        target = lg.hammered(TABLE["held 2"].text)
        self.assertIn(target, [getattr(c, "text", None) for c in SUNG])
        import hashlib
        lg.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertNotIn(target, [getattr(c, "text", None) for c in lg.cues(lyrics=PAGE)])
        finally:
            lg.BLOCKED.clear()

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 70)
        self.assertGreater(len(pictures), 5 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = lg.slot_report(PAGE, words=False)
        self.assertIn("1:20.6", report)                 # drop 1's first chopped line, on beat 3.3 of bar 44
        for w in NATO:
            self.assertNotIn(w, report.lower())


class Pictures(unittest.TestCase):
    def test_the_songs_pictures_are_in_the_shared_kit(self):
        for name in lg.PICTURES:
            self.assertIs(icons.ICONS[name], lg.PICTURES[name])
            for k in range(lg.PICTURES[name].steps):
                points = icons.icon(name, k)
                self.assertTrue(5 <= len(points) <= 60, f"{name} {k}")
                self.assertLessEqual(art.frame_bounds(points), 220)


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set()
        for text in lg.OWN_WORDS + lg.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 4)
        for text in texts:
            for w in re.findall(r"[A-Z0-9]+", text.upper()):
                self.assertIn(w, ok, text)

    def test_the_artists_then_the_title_are_thanked_last_and_can_be_read(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in lg.CREDITS]
            self.assertEqual([c.text for c in credits], list(lg.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.4 * BAR, cue.text)
            title = cues[-2]
            self.assertEqual(title.text, "LONG GOODBYE")
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)


if __name__ == "__main__":
    unittest.main()
