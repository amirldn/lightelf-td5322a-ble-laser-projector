"""The Finsbury show (shows/tracks/finsbury.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a frame,
no size pulse on a frame that is gone within a bar and a half), give every sung line a picture on its words (the
few that are scored otherwise are named, with the reason), bring the globe back hotter on every drop, keep the
rainbow for the peak, keep blocked words off the wall, give eight bars to the haze, and thank the artists. The lyric
tests use neutral placeholder text shaped like the pasted lyrics page (no section headers, about sixty short lines):
the song's words are not in this repo."""

import hashlib
import random
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, motion
from shows.tracks import finsbury as song

SHORT = "vil lix tiz fiz lat tav tix vat yit jil zet jat".split()       # placeholder words, short and cheap to draw


def line(n: int, words: int = 8) -> str:
    """Placeholder line n: `words` short words, each line its own."""
    return " ".join(SHORT[(n * 5 + i * 7) % len(SHORT)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(60)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
ROLES = [s.role for s in song.slots(PAGE)[0]]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = ((0, 2), (22, 0), (49, 0), (77, 1.25))  # the globe develops after the opening impacts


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


def role(cue) -> str:
    return getattr(cue, "role", None) or "-"


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 80)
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

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(song.score(PAGE).missed, [])
        self.assertEqual(song.score("").missed, [])

    def test_it_ends_dark_as_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(SUNG[-1].at, bar(song.END), places=3)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Finsbury", "Harris Thomas, Cave.din"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """160 BPM from 0.014 s; the drops come in on these bar lines; the song stops on bar 91."""
        self.assertAlmostEqual(song.BPM, 160.0)
        self.assertAlmostEqual(bar(0), 0.014, places=3)
        self.assertAlmostEqual(bar(20), 30.01, places=2)         # drop 1
        self.assertAlmostEqual(bar(47), 70.51, places=2)         # drop 2's stab
        self.assertAlmostEqual(bar(76), 114.01, places=2)        # drop 3
        self.assertAlmostEqual(bar(song.END), 136.51, places=2)
        self.assertIn("RAINBOW", song.where(bar(76) + 0.1))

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
                self.assertLessEqual(b.at - a.at, (4 if builtin(a) else 2) * BAR + 0.01, a.label)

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

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in song.LIVELY:
            mine = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(mine, mine[1:]):
                if not builtin(a):
                    self.assertLessEqual(b.at - a.at, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")

    def test_beams_and_line_figures_play_through_the_song(self):
        lists = [c for c in SUNG if show.is_program(c) and not builtin(c)]
        figures = [c for c in SUNG if str(getattr(c, "look", "")).startswith(("haze:", "geo:", "reel:"))
                   and not show.is_program(c)]
        self.assertGreaterEqual(len(lists), 12)
        self.assertGreaterEqual(len(lists) + len(figures), 20)


class Drops(unittest.TestCase):
    def test_every_drop_strikes_on_the_downbeat_out_of_the_dark(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                at_impact = bar(n, song.DROP_BEATS.get(n, 0))
                j = next(i for i, cue in enumerate(cues) if abs(cue.at - at_impact) < 0.001)
                hit, dark = cues[j], cues[j - 1]
                self.assertTrue(show.is_program(hit), f"bar {n}: the impact must not trace in early")
                self.assertEqual(dark.kind, show.BLACKOUT, f"bar {n}")
                self.assertGreaterEqual(hit.at - dark.at, 0.7)
                self.assertTrue(all(scene.channels.get("size", 0) == 0 for scene in hit.scenes))
        self.assertAlmostEqual(bar(song.PEAK, song.DROP_BEATS[song.PEAK]), 114.764, places=3)

    def test_a_riser_runs_into_drops_two_and_three(self):
        for n in (47, 76):
            before = [c for c in SUNG if bar(n - 2) <= c.at < bar(n) and show.is_program(c)]
            self.assertTrue(any(c.label.startswith("Riser") for c in before), n)

    def test_the_motif_comes_back_hotter_each_time_to_the_peak(self):
        hits = [at(SUNG, n, beat)[0] for n, beat in MOTIF]
        for cue in hits:
            self.assertIn("globe", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1])), 6)                     # the whole rainbow, at last
        self.assertLess(max(len(colours(c)) for c in hits[:-1]), 4)
        self.assertEqual(len({tuple(sorted(colours(c))) for c in hits}), len(MOTIF))
        self.assertLess(len(hits[0].points), len(hits[1].points))        # far off, then in beams
        self.assertIn("knot", hits[2].names)                             # the A-Knot beside it on drop 2

    def test_the_end_answers_the_intro_at_home_in_finsbury(self):
        for cues in (SUNG, OURS):
            home = next(c for c in cues if role(c) == "f4")
            self.assertEqual(set(home.names), {"clock_tower", "heart"})
            self.assertGreaterEqual(len(colours(home)), 4)

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and not builtin(c)]
            self.assertFalse([c.label for c in lists if c.at < peak and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) or many(c) for c in lists if c.at >= peak), 1)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 5)


class Literal(unittest.TestCase):
    """Where a line names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_cities_are_their_landmarks(self):
        want = {"a0": "leaning_tower", "a2": "handbag", "a4": "palm", "a6": "clock_tower", "b4": "clock_tower",
                "b5": "house", "d0": "smartphone", "d1": "record", "d6": "airliner", "d11": "ballerina",
                "d17": "speaker", "x0": "leaning_tower", "x6": "clock_tower", "e3": "pin", "e7": "airliner"}
        for cues in (SUNG, OURS):
            for r, name in want.items():
                cue = next(c for c in cues if role(c) == r)
                self.assertIn(name, cue.names, cue.label)
            both = next(c for c in cues if role(c) == "d7")
            self.assertEqual(set(both.names), {"eiffel_tower", "temple"})

    def test_the_projectors_world_map_is_the_trip_and_its_parrot_the_flight(self):
        looks = {c.look: c for c in SUNG if builtin(c)}
        self.assertAlmostEqual(looks["prog:animation_a:1"].at, bar(36, 0.8), places=3)
        self.assertAlmostEqual(looks["prog:animation_a:10"].at, bar(61, 0.8), places=3)


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len(set(knots)))
        drawn_in = [c for c in SUNG if "knot" in getattr(c, "names", ())]       # and drawn into the song's own pictures
        self.assertGreaterEqual(len(drawn_in), 2)

    def test_the_projectors_own_animations_get_big_moments(self):
        self.assertGreaterEqual(len(set(self.looks("prog:"))), 2)

    def test_the_line_looks_are_many(self):
        self.assertGreaterEqual(len(set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:") + self.looks("reel:"))), 11)

    def test_eight_bars_go_to_the_haze_with_no_picture(self):
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        for cues in (SUNG, OURS):
            mine = [c for c in cues if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
            self.assertGreaterEqual(len(mine), 6)
            for c in mine:
                self.assertFalse(getattr(c, "names", ()), c.label)
                self.assertFalse(getattr(c, "text", None), c.label)
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 60, c.label)                    # few points, long lines

    def test_a_drop_gets_a_haze_sweep_one_time_in_three_by_a_seeded_roll(self):
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROPS if random.Random(f"finsbury:{n}").random() < 1 / 3))
        rolls = [n for slug in "abcdefghij" for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 30)                                         # sometimes, not always
        sweeps = [c for c in SUNG if c.label.startswith("A haze sweep")]
        self.assertEqual(len(sweeps), len(song.HAZE_DROPS))


class Sung(unittest.TestCase):
    def test_no_beam_runs_through_a_word(self):
        """A line's word sits in its band (WORD_Y, give or take its height); the long beams of the frame (anything
        longer than a letter's stroke) all stop below that band, so the word is never crossed."""
        low, high = song.WORD_Y - 90, song.WORD_Y + 90
        worded = [c for c in SUNG if getattr(c, "role", None) and getattr(c, "text", None) and c.kind == show.FRAME]
        self.assertGreaterEqual(len(worded), 20)
        for cue in worded:
            for a, b in zip(cue.points, cue.points[1:]):
                if b[2] and abs(b[0] - a[0]) + abs(b[1] - a[1]) > 200:
                    self.assertFalse(min(a[1], b[1]) < high and max(a[1], b[1]) > low, cue.label)
        for y in (song.beneath(("red",), -190)):
            self.assertLessEqual(y[1], -190)

    def test_the_page_is_dealt_out_by_its_place(self):
        table, notes = song.slots(PAGE)
        for letter, phrases in song.PHRASES.items():
            for k, (*_, index) in enumerate(phrases):
                self.assertEqual(TABLE[f"{letter}{k}"].text, line(index))
        self.assertEqual(notes, [])
        short, notes = song.slots("\n".join(line(n) for n in range(8)))
        self.assertTrue(notes)                                   # a short page: the missing lines are pictures only

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "finsbury-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(notes, [])
            self.assertEqual(song.score().missed, [])
            worded = [c for c in song.cues() if getattr(c, "text", None) and role(c) != "-"]
            self.assertGreaterEqual(len(worded), 22)

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line not scored otherwise (COVERED) has a frame of its own
        whole on its measured onset (or, for a refrain sung over a drop's hit, on its word), one part."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for r in ROLES:
                slot, mine = table[r], [c for c in cues if role(c) == r]
                if r in song.COVERED:
                    self.assertFalse(mine, r)
                    continue
                self.assertTrue(mine, r)
                self.assertTrue(all(c.names for c in mine), r)
                onset = bar(*song.WORD_AT[r]) if r in song.WORD_AT else bar(slot.bar)
                self.assertTrue(any(abs(c.at - onset) < 0.01 for c in mine), r)
                for cue in mine:
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", r)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=r)

    def test_what_scores_the_lines_without_a_frame_is_there(self):
        self.assertLessEqual(len(song.COVERED), 11)
        looks = {c.look for c in SUNG if getattr(c, "look", None)}
        self.assertIn("prog:animation_a:1", looks)               # d8-d10
        self.assertIn("prog:animation_a:10", looks)              # e1-e2
        self.assertTrue([c for c in SUNG if bar(40) <= c.at < bar(42) and show.is_program(c)])   # d13-d16: beams
        self.assertTrue(any(show.is_program(c) and abs(c.at - bar(20)) < 0.001 for c in SUNG))   # b7: dark into the hit

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the picture of some lines."""
        def first(r):
            c = next(c for c in SUNG if role(c) == r)
            b = (c.at - song.BAR0) / BAR
            return int(b), round(b % 1 * 4, 2)
        self.assertEqual(first("a0"), (4, 0.75))
        self.assertEqual(first("b0"), (12, 0.75))
        self.assertEqual(first("c0"), (21, 0.0))
        self.assertEqual(first("d0"), (28, 0.75))
        self.assertEqual(first("d18"), (43, 0.75))
        self.assertEqual(first("r0"), (48, 0.75))
        self.assertEqual(first("x0"), (52, 0.75))
        self.assertEqual(first("e0"), (60, 0.75))
        self.assertEqual(first("f4"), (82, 0.75))

    def test_the_refrains_word_never_looks_the_same_twice(self):
        words = [c for c in SUNG if role(c) in song.BACK]
        self.assertEqual(len(words), len(song.BACK_LOOKS))
        self.assertTrue(all(c.text for c in words))
        self.assertEqual(len({c.label.rsplit(") ", 1)[-1] for c in words}), len(words))
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c))), tuple(c.names)) for c in words}), len(words))

    def test_the_words_read(self):
        """One copy, in the show's hand, in one colour beside its picture, never doubled."""
        for cue in [c for c in SUNG if getattr(c, "text", None) and role(c) != "-"]:
            self.assertIn(song.FONT, cue.label)
            self.assertNotIn("double", cue.label)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["a0"].text, song.LINES["a0"][1])
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("leaning_tower" in c.names for c in cues if role(c) == "a0"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 24)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 45)
        self.assertGreater(len(pictures), 4 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in SHORT:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:06.3", report)                 # the first chorus line, bar 4, beat 0.75
        for w in SHORT:
            self.assertNotRegex(report.lower(), rf"\b{w}\b")
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.OWN_WORDS) | set(song.CREDITS)
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            self.assertIn(text, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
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

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
