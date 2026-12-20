"""The Unconditional show (shows/tracks/unconditional.py): it must fit the projector, stay on the song's measured grid
(140 BPM, bar 0 at 0.015 s), never sit still, put ONE whole frame on the wall for every moment that has to be seen
(nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give every
sung line a picture (or its word, or in the haze a new beam look) on its onset, bring the motif (the lock) back
every time and bigger, keep the rainbow for the peak, keep blocked words off the wall and beams out of the letters,
give eight bars to beams in the haze, and thank the artist. The lyric tests use neutral placeholder text shaped like
the pasted lyrics page (no section headers, fifty-seven lines): the song's words are not in this repo."""

import hashlib
import math
import random
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, library, motion, songs
from shows.tracks import unconditional as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 7) -> str:
    """Placeholder line n: `words` words, each line its own."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(song.PAGE_LINES)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = song.LINES
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
BUILTIN = [c for c in SUNG if show.is_program(c) and getattr(c, "look", "").startswith("prog:")]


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


def dark_lead(cue: show.Cue) -> float:
    """Seconds a frame is dark before its first lit point arrives."""
    return next(i for i, p in enumerate(cue.points) if p[2]) / motion.WIRE


def in_builtin(t: float) -> bool:
    return any(bar(a) - 0.01 <= t < bar(b) - 0.01 for a, b in song.BUILTINS)


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 100)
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

    def test_it_ends_dark_as_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION - 0.5)
        self.assertAlmostEqual(SUNG[-1].at, bar(104, 2.5), places=3)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Unconditional", "MPH"))
        self.assertEqual(songs.BESPOKE["unconditional"], "shows.tracks.unconditional")

    def test_its_pictures_are_in_the_shared_kit_and_inside_its_box(self):
        self.assertEqual(set(song.MINE), {"heart_in_hands", "car_front", "padlock"})
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 66, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=100)), 100, name)   # the kit's ±100 box


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """140 BPM (not the beat tracker's 70); the sub bass comes in on bar 33 (56.59 s) and stops at bar 57."""
        self.assertAlmostEqual(song.BPM, 140.0)
        self.assertAlmostEqual(bar(0), 0.015, places=3)
        self.assertAlmostEqual(bar(33), 56.59, delta=0.03)
        self.assertAlmostEqual(bar(57), 97.73, delta=0.03)
        self.assertLess(bar(104, 2.5), song.DURATION - 0.5)
        self.assertIn("RAINBOW", song.where(bar(song.PEAK) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                q = (cue.at - song.BAR0) / (BEAT / 4)
                self.assertAlmostEqual(q, round(q), places=3, msg=cue.label)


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

    def test_every_send_keeps_a_little_slack(self):
        for cue in SUNG:
            if cue.slack is not None:
                self.assertGreaterEqual(cue.slack, 0.1 - 1e-6, cue.label)


class Moves(unittest.TestCase):
    def test_the_wall_is_never_dark_for_long_except_before_a_drop_and_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:-1]):
                if a.kind == show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)

    def test_nothing_holds_longer_than_two_bars_and_a_bit(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, 2.5 * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue) and not getattr(cue, "look", "").startswith("prog:"):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_where_the_song_moves_every_picture_turns_and_every_word_sways(self):
        for cues in (SUNG, OURS):
            for cue in cues:
                b = (cue.at - song.BAR0) / BAR
                if cue.kind == show.FRAME and any(first <= b < last for first, last, _ in song.LIVELY):
                    if getattr(cue, "text", None):
                        self.assertGreaterEqual(cue.cnf[11], 150, cue.label)
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_quarter(self):
        """Outside the risers, the dark before a hit and the projector's own animations (each plays for two bars);
        a beam list itself changes every beat or faster inside that."""
        for first, last in ((33, 56), (73, 97)):
            near = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(near, near[1:]):
                if "Riser" in a.label or a.kind == show.BLACKOUT or in_builtin(a.at):
                    continue
                self.assertLessEqual(b.at - a.at, 1.3 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s: {a.label}")


class Drops(unittest.TestCase):
    def test_the_love_lock_stays_on_the_word_and_beams_answer_the_kick(self):
        for n, picture in zip(song.DROPS, (motion.CROSS, motion.SUN)):
            lock = next(c for c in SUNG if abs(c.at - bar(n)) < 0.01)
            self.assertIn("padlock", lock.names)
            answer = next(c for c in SUNG if abs(c.at - bar(n, song.DROP_ANSWER_BEAT)) < 0.01)
            self.assertTrue(show.is_program(answer))
            self.assertEqual(answer.scenes[1].picture, picture)

    def test_every_drop_lands_out_of_the_dark(self):
        for n in song.DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            self.assertEqual(drop.kind, show.FRAME, f"bar {n}")
            if before.kind == show.BLACKOUT:
                self.assertGreaterEqual(drop.at - drop.seconds - before.at, song.BLACKOUT - 0.05, f"bar {n}")
            else:
                self.assertGreaterEqual(dark_lead(drop), song.SHORT_BLACKOUT - 0.02, f"bar {n}")

    def test_a_riser_climbs_into_the_big_drops(self):
        for n in song.RISERS:
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 3) < c.at < bar(n) and "Riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_escalates_to_the_rainbow(self):
        lock = lambda c: c.kind == show.FRAME and "padlock" in getattr(c, "names", ())
        hits = [next(c for c in SUNG if lock(c) and bar(n) - 0.01 <= c.at < bar(n + 1)) for n in song.MOTIF]
        looks = [(tuple(sorted(colours(c))), len(c.points) // 8, c.label) for c in hits]
        self.assertEqual(len(set(looks)), len(looks))
        peak = hits[song.MOTIF.index(song.PEAK)]
        self.assertEqual(len(colours(peak)), 6)
        self.assertLess(len(hits[0].points), 100)
        self.assertIn("knot", hits[song.MOTIF.index(33)].names)                # the knot over it at drop 1
        self.assertTrue(any("knot" in getattr(c, "names", ()) and "heart_in_hands" in c.names    # and in the bookend
                            for c in SUNG if bar(97) <= c.at < bar(99)))

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) or many(c) for c in lists if c.at < peak))
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 4)


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_by_its_place_and_the_unsung_lines_are_noted(self):
        table, notes = song.slots(PAGE)
        for role in LINES:
            self.assertEqual(TABLE[role].text, line(song.PAGE[role]), role)
        self.assertEqual(len(notes), len(song.UNSUNG))
        self.assertEqual(song.UNSUNG, song.CREDITED)
        self.assertEqual(len(set(song.PAGE.values())) + len(song.UNSUNG), song.PAGE_LINES)
        arrivals = {role for role, kind in song.KIND.items() if kind == song.A}
        self.assertEqual({song.PAGE[r] for r in arrivals}, set(song.ARRIVALS) - set(song.CREDITED))

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "unconditional-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            self.assertTrue(all(s.text for s in song.slots()[0]))
            self.assertEqual(len(song.slots()[1]), len(song.UNSUNG))
            self.assertEqual(song.score().missed, [])

    def test_every_line_gets_a_picture_on_its_onset(self):
        """With the lyrics page and without it: every line has a cue of its own on the line's measured onset, and
        every frame of the line is whole while it is sung (plus a little), one part, on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                onset = bar(slot.bar)
                haze = song.HAZE_BARS[0] <= slot.bar < song.HAZE_BARS[1]          # the haze: a new beam look on the onset
                self.assertTrue(any(abs(c.at - onset) < 0.01 and (c.names or getattr(c, "text", None) or haze) for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 2) * BEAT, role)
                    for when, k, how in getattr(cue, "lands", []):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some lines."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(round(b, 4) // 1), round(b % 1 * 4, 2) % 4, c.names
        self.assertEqual(first("a1"), (8, 0.0, ("car_front",)))
        self.assertEqual(first("a2"), (9, 0.0, ("heart",)))
        self.assertEqual(first("c0"), (32, 0.0, ("car_front",)))
        self.assertEqual(first("c1"), (33, 0.0, ("padlock", "knot")))
        self.assertEqual(first("d3"), (53, 0.5, ("record",)))
        self.assertEqual(first("e5"), (67, 0.0, ("padlock",)))
        self.assertEqual(first("f0"), (73, 0.0, ("padlock",)))
        self.assertEqual(first("g2"), (92, 0.0, ("car_front",)))

    def test_the_titles_word_never_looks_the_same_twice(self):
        hooks = [next(c for c in SUNG if getattr(c, "role", None) == role) for role in song.TITLE_SPOTS]
        self.assertTrue(all(c.text for c in hooks))
        self.assertEqual(len({c.label.split(": ", 1)[1] for c in hooks}), len(hooks))
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in hooks}), len(hooks))

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment keeps its picture."""
        target = song.key_word(TABLE["c2"].text, song.WORD_AT["c2"])
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(all(c.names for c in cues if getattr(c, "role", None) == "c2"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_their_own_lines_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertEqual(len(mine), len(song.WORD_AT))
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")
            self.assertEqual(cue.text, song.key_word(TABLE[cue.role].text, song.WORD_AT[cue.role]))

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 40)
        self.assertGreater(len(pictures), 3 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:07.8", report)                 # the first line, bar 4 beat 2.25
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(40), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set()
        for text in song.OWN_WORDS + song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$']+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$']+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artist_is_thanked_then_the_title_at_the_end(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS + (song.CREDIT_TITLE,) and c.at > bar(99)]
            said = [c.text for i, c in enumerate(credits) if i == 0 or credits[i - 1].text != c.text]     # the artist twice, dressed anew
            self.assertEqual(said, list(song.CREDITS) + [song.CREDIT_TITLE])
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.6, cue.text)          # whole for 1.6 s, after it draws in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertGreaterEqual(cue.cnf[11], 200, cue.text)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)

    def test_the_title_word_comes_back_differently(self):
        """Without the page: in the build and in the credits, two different ways."""
        names = [c for c in OURS if getattr(c, "text", None) == song.TITLE_WORDS[0]]
        self.assertEqual(len(names), 2)
        self.assertEqual(len({(tuple(sorted(colours(c))), c.label.split(":")[0]) for c in names}), len(names))

    def test_every_word_is_dressed(self):
        worded = [c for c in SUNG if getattr(c, "text", None) and c.at < bar(99)]
        self.assertGreaterEqual(len(worded), 9)
        dress = ("heartbeat", "hearts", "heart", "sheets", "headlight beams")
        self.assertTrue(all(any(d in c.label for d in dress) for c in worded))
        self.assertTrue(all(c.cnf[11] >= 150 and not any(v >= 128 for v in c.cnf[6:11]) for c in worded))   # they sway, never turn


class Variety(unittest.TestCase):
    """The user's standing ask: every song feels different. Library looks are tagged with their id (`look`)."""
    looks = [getattr(c, "look", None) for c in SUNG if getattr(c, "look", None)]

    def test_the_a_knot_comes_in_many_forms(self):
        knots = [i for i in self.looks if i.startswith("logo:")]
        drawn_in = [c for c in SUNG if "drawing itself in" in c.label]
        self.assertGreaterEqual(len(set(knots)), 4)
        self.assertEqual(len(set(knots)), len(knots))                                        # never the same one twice
        self.assertGreaterEqual(len(drawn_in), 2)                                            # brand.knot_partial
        self.assertGreaterEqual(sum("knot" in getattr(c, "names", ()) for c in SUNG), 6)       # mixed into the pictures too

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 2)
        for cue in BUILTIN:
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 1.75 * BAR - 0.01, cue.label)
        spans = [((c.at - song.BAR0) / BAR, (SUNG[SUNG.index(c) + 1].at - song.BAR0) / BAR) for c in BUILTIN]
        self.assertEqual(len(spans), len(song.BUILTINS))
        for (a, b), (x, y) in zip(spans, song.BUILTINS):
            self.assertAlmostEqual(a, x, places=3)
            self.assertLessEqual(b, y + 1)

    def test_a_wide_range_of_line_looks(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.split(":")[0] in ("geo", "seq", "haze", "reel")}), 14)

    def test_nothing_reserved_for_other_shows(self):
        for i in self.looks:
            if i != "logo:knot_rainbow":                     # the mark in every colour: at the peak only
                self.assertNotIn("reserved", library.get(i).base, i)
        self.assertTrue(all(c.at >= bar(song.PEAK) for c in SUNG if getattr(c, "look", None) == "logo:knot_rainbow"))

    def test_the_haze_section_is_beams_in_the_air(self):
        """Eight bars with no picture and no word on the wall: only haze looks and beam lists."""
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        cues = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
        self.assertGreaterEqual(len(cues), 8)
        for cue in cues:
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "").startswith(("haze:", "reel:")), cue.label)
                self.assertFalse(getattr(cue, "text", None) or getattr(cue, "names", ()), cue.label)
        landed = {getattr(c, "role", None) for c in cues}
        self.assertTrue({"e0", "e1", "e2", "e3"} <= landed)                  # every sung phrase lands a new haze look

    def test_each_drop_draws_its_haze_sweep_reproducibly(self):
        ends = dict(zip(song.DROPS, song.DROPS[1:] + (97,)))
        for n in song.DROPS:
            self.assertEqual(song.HAZE_SWEEPS[n], random.Random(f"unconditional:{n}").random() < 1 / 3)
            sweeps = [c for c in SUNG if "haze sweep" in c.label and bar(n) <= c.at < bar(ends[n])]
            self.assertEqual(bool(sweeps), song.HAZE_SWEEPS[n], n)

    def test_no_beam_crosses_a_word(self):
        """The heartbeat lines, hearts, sheets, fans and beams round a word stay clear of its letters: no long lit
        segment (a beam, a rule, a heartbeat's run) passes through the box the letters fill."""
        worded = [c for c in SUNG if c.kind == show.FRAME and getattr(c, "text", None) and c.text not in song.CREDITS]
        self.assertGreaterEqual(len(worded), 9)
        for cue in worded:
            left, right, bottom, top = cue.box
            for a, b in zip(cue.points, cue.points[1:]):
                if b[2] and math.hypot(a[0] - b[0], a[1] - b[1]) > max(150, 1.6 * (top - bottom)):   # longer than a letter's stroke
                    for f in (0.1, 0.3, 0.5, 0.7, 0.9):
                        x, y = a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])
                        self.assertFalse(left < x < right and bottom < y < top, f"{cue.label}: a beam crosses the letters")


if __name__ == "__main__":
    unittest.main()
