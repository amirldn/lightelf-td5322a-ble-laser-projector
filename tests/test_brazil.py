"""The Brazil show (shows/tracks/brazil.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a frame,
no size pulse on a frame that is gone within a bar and a half), give every sung phrase a picture on its words, bring
the motif back bigger on every hit, keep the rainbow for the peak, keep blocked words off the wall, give a whole
build to the haze, and thank the artist. The lyric tests use neutral placeholder text shaped like the pasted lyrics
page (no section headers, twenty-three short lines): the song's words are not in this repo."""

import hashlib
import random
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, motion
from shows.tracks import brazil as song

SHORT = "vil lix tiz fiz lat tav tix vat yit jil zet jat".split()       # chanted words are short and cheap to draw


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` short words, each line its own."""
    return ", ".join(SHORT[(n * 5 + i * 7) % len(SHORT)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(23)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
ROLES = [s.role for s in song.slots(PAGE)[0]]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = ((4, 2), (27, 2.5), (65, 2), (71, 2.5), (79, 2.5))     # the diamond and globe, bigger and hotter each time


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


def at(cues, n, beat=0.0, tol=0.02):
    return [c for c in cues if abs(c.at - bar(n, beat)) < tol and c.kind == show.FRAME]


def builtin(cue) -> bool:
    return (getattr(cue, "look", None) or "").startswith("prog:")


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 110)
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
        self.assertEqual((song.TITLE, song.ARTIST), ("Brazil", "MPH"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """139.989 BPM; the boom of every drop comes in on these bar lines."""
        self.assertAlmostEqual(song.BPM, 139.989)
        self.assertAlmostEqual(bar(0), 1.496, places=3)
        self.assertAlmostEqual(bar(27), 47.79, places=2)         # drop 1
        self.assertAlmostEqual(bar(71), 123.22, places=2)        # drop 2
        self.assertIn("RAINBOW", song.where(bar(79) + 0.1))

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
    def test_the_wall_is_never_dark_for_long_except_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:-1]):
                if a.kind == show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)

    def test_nothing_holds_longer_than_two_bars_but_the_projectors_own_animations(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, (3 if builtin(a) else 2) * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                own = all(sc.group.startswith("animation") for sc in cue.scenes)   # the projector's own animations play by themselves
                self.assertTrue(own or motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_in_the_drops_every_picture_turns_and_every_word_sways(self):
        for cues in (SUNG, OURS):
            for cue in cues:
                b = (cue.at - song.BAR0) / BAR
                if cue.kind == show.FRAME and any(first <= b < last for first, last in song.LIVELY):
                    if getattr(cue, "look", None):
                        continue                                    # a library look keeps its own motion
                    if getattr(cue, "text", None):
                        self.assertGreaterEqual(cue.cnf[11], 150, cue.label)
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_no_frame_merely_drifts(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and not getattr(cue, "look", None) and not any(v >= 128 for v in cue.cnf[6:11]):
                self.assertGreaterEqual(cue.cnf[11], 40 if cue.label.startswith("The count") else song.WARP_FLOOR, cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((27, 50), (71, 94)):
            mine = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(mine, mine[1:]):
                if not builtin(a):
                    self.assertLessEqual(b.at - a.at, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")

    def test_beams_play_through_much_of_the_song(self):
        lists = [c for c in SUNG if show.is_program(c)]
        self.assertGreaterEqual(len(lists), 40)


class Drops(unittest.TestCase):
    def test_first_light_on_the_kick_after_the_count_or_chant(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < 0.08)
                cue = cues[i]
                if n in (27, 71):
                    self.assertEqual(cues[i - 1].text, "3")
                    self.assertAlmostEqual(cues[i - 1].at, bar(n, -2))
                    first = next(k for k, p in enumerate(cue.points) if p[2])
                    lit = cue.send_start + cue.seconds * (first + 1) / len(cue.points)
                    self.assertAlmostEqual(lit, bar(n))
                    self.assertGreaterEqual(lit - cue.send_start, 0.3)
                    self.assertLess(cue.at - lit, 0.06)
                else:
                    self.assertTrue(show.is_program(cue))
                    self.assertAlmostEqual(cue.at, bar(n))
                    self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                    self.assertAlmostEqual(cue.at - cues[i - 1].at, 1.05)

    def test_the_count_lands_a_number_on_each_counted_word_never_late(self):
        for n, role in zip(song.COUNTS, ("n0", "n1")):
            mine = [c for c in SUNG if getattr(c, "role", None) == role]
            self.assertEqual([c.text for c in mine], ["1", "2", "3"])
            for cue, beat in zip(mine, song.COUNT_BEATS):
                self.assertLessEqual(cue.at, bar(n, beat) + 0.01, cue.label)
                self.assertGreaterEqual(cue.at, bar(n, beat) - 0.6 * BEAT, cue.label)

    def test_the_motif_comes_back_on_every_hit_hotter_each_time(self):
        hits = [at(SUNG, n, beat)[0] for n, beat in MOTIF]
        for cue in hits:
            self.assertIn("flag_diamond", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1])), 6)                     # the whole rainbow, at last
        self.assertLess(max(len(colours(c)) for c in hits[:-1]), 4)
        self.assertEqual(len({tuple(sorted(colours(c))) for c in hits}), 5)
        self.assertIn("knot", hits[3].names)                             # the A-Knot for its globe on drop 2

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and not builtin(c)]
            self.assertFalse([c.label for c in lists if c.at < peak and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            # The two rainbow openings run as Programs, leaving the four original picture changes intact.
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 4)
            for n in (79, 87):
                self.assertTrue(any(abs(c.at - bar(n)) < 1e-6 and flowing(c) for c in lists))


class Literal(unittest.TestCase):
    """Where a phrase names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_shouts_get_the_megaphone(self):
        for cues in (SUNG, OURS):
            for role in ("o0", "o1"):
                cue = next(c for c in cues if getattr(c, "role", None) == role)
                self.assertIn("megaphone", cue.names)

    def test_the_word_for_take_it_comes_with_a_hand(self):
        for cues in (SUNG, OURS):
            for role in ("g0", "g1", "g2", "g4"):
                cue = next(c for c in cues if getattr(c, "role", None) == role)
                self.assertTrue({"hand", "hand_drum", "hands"} & set(cue.names), cue.label)

    def test_the_word_for_go_comes_with_something_going(self):
        going = {"arrow", "runner", "airliner", "race_car", "rocket", "birds", "wave", "surfer", "football", "sun"}
        mine = [c for c in SUNG if getattr(c, "text", None) and (getattr(c, "role", None) or "-")[:1] in "cb"]
        self.assertGreaterEqual(len(mine), 7)            # a word too dear to draw beside its picture leaves the picture alone
        for cue in mine:
            self.assertTrue(going & set(cue.names), cue.label)

    def test_with_the_real_page_every_chanted_word_fits_beside_its_picture(self):
        if not song.LYRICS_FILE.is_file():
            self.skipTest("no lyrics page here")
        worded = [c for c in song.cues() if getattr(c, "text", None) and (getattr(c, "role", None) or "-")[:1] in "cbg"]
        self.assertEqual(len(worded), 14)                # the word for go ten times less the sixth line, take it five
        self.assertTrue(all(c.names for c in worded))


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 6)
        self.assertEqual(len(knots), len(set(knots)))
        self.assertTrue(any("knot" in getattr(c, "names", ()) for c in SUNG))       # and drawn into the song's own pictures

    def test_the_projectors_own_animations_get_big_moments(self):
        self.assertGreaterEqual(len(set(self.looks("prog:"))), 3)

    def test_the_line_looks_are_many(self):
        self.assertGreaterEqual(len(set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:") + self.looks("reel:"))), 20)

    def test_the_build_gives_eight_bars_to_the_haze_with_no_picture(self):
        first, last = song.HAZE_BARS
        for cues in (SUNG, OURS):
            mine = [c for c in cues if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
            self.assertEqual(len(mine), last - first)
            for c in mine:
                self.assertTrue(c.look.startswith(("haze:", "reel:")), c.label)
                self.assertFalse(getattr(c, "names", ()), c.label)
                self.assertLessEqual(len(c.points or []), 60, c.label)                    # few points, long lines

    def test_a_drop_gets_a_haze_sweep_one_time_in_three_by_a_seeded_roll(self):
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROPS if random.Random(f"brazil:{n}").random() < 1 / 3))
        rolls = [n for slug in "abcdefghij" for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 60)                                         # sometimes, not always

    def test_every_drop_can_take_its_haze_sweep(self):
        kept = song.HAZE_DROPS
        song.HAZE_DROPS = song.DROPS
        try:
            self.assertEqual(song.score(PAGE).missed, [])
            sweeps = [c for c in song.cues(lyrics=PAGE) if c.label.startswith("A haze sweep")]
            self.assertEqual(len(sweeps), len(song.DROPS))
        finally:
            song.HAZE_DROPS = kept


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_out_a_line_a_phrase(self):
        table, notes = song.slots(PAGE)
        self.assertEqual([TABLE[r].text for r in ROLES], [line(n) for n in range(23)])
        self.assertEqual(notes, [])

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "brazil-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(notes, [])
            self.assertEqual(song.score().missed, [])

    def test_every_sung_phrase_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every phrase has a frame of its own whole on the phrase's measured
        onset (the count: a little before), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in ROLES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(all(c.names for c in mine), role)
                onset = bar(slot.bar)
                if role.startswith("n"):
                    self.assertTrue(onset - 0.6 * BEAT <= mine[0].at <= onset + 0.01, role)
                    continue
                self.assertTrue(any(abs(c.at - onset) < 0.01 for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 1) * BEAT, role)
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some phrases."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(b), round(b % 1 * 4, 2)
        self.assertEqual(first("c0"), (7, 0.0))
        self.assertEqual(first("o0"), (23, 0.0))
        self.assertEqual(first("g0"), (34, 0.0))
        self.assertEqual(first("b1"), (52, 2.5))
        self.assertEqual(first("o1"), (67, 0.0))
        self.assertEqual(first("g4"), (94, 0.0))

    def test_the_recurring_words_never_look_the_same_twice(self):
        for letters in ("cb", "g"):
            words = [c for c in SUNG if getattr(c, "text", None) and (getattr(c, "role", None) or "-")[:1] in letters]
            self.assertGreaterEqual(len(words), 5)
            self.assertEqual(len({c.label.rsplit(") ", 1)[-1] for c in words}), len(words))
            self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c))), tuple(c.names)) for c in words}), len(words))

    def test_the_words_read(self):
        """One copy, in the show's font, with every point it costs (never thinned past reading), in one colour."""
        for cue in [c for c in SUNG if getattr(c, "text", None) and (getattr(c, "role", None) or "-")[:1] in "cbg"]:
            self.assertIn(song.FONT, cue.label)
            self.assertNotIn("double", cue.label)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["g0"].text, song.TAKE)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("hand" in c.names for c in cues if getattr(c, "role", None) == "g0"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_the_blocklist_holds_the_chant_s_insult(self):
        self.assertEqual(len(song.BLOCKED), 1)
        self.assertIsNone(song.clean("O"))                                             # one letter is no word

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 10)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 40)
        self.assertGreater(len(pictures), 4 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in SHORT:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:13.5", report)                 # the first line, bar 7
        for word in SHORT:
            self.assertNotRegex(report.lower(), rf"\b{word}\b")
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.OWN_WORDS) | set(song.CREDITS)
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            self.assertIn(text, ok, text)

    def test_the_artist_is_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            title = cues[-2]
            self.assertEqual(title.text, song.WORD)
            for cue in credits + [title]:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after drawing in
                self.assertGreaterEqual(len(cue.points), 70, cue.text)
                self.assertTrue(cue.cnf[5] and cue.cnf[11] >= 200, cue.text)          # breathing and swaying
                fan_top = max(p[1] for p in song.credit_fans(("white", "white")))       # the beams stay under the name
                name = [p for p in cue.points if p[2] and p[1] > fan_top]
                self.assertGreaterEqual(len(name), 30, cue.text)
                self.assertGreater(min(p[1] for p in name), fan_top + 20, cue.text)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


if __name__ == "__main__":
    unittest.main()
