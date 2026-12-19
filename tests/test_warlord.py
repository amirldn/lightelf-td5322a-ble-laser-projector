"""The Warlord show (shows/tracks/warlord.py): it must fit the projector, stay on the song's measured grid (134.999 BPM,
bar 0 at 1.791 s), never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing
timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give every sung line
a cue of its own on its onset (a picture, its word or beams on the line), bring the motif (the headstone) back every
time and bigger, keep the rainbow for the peak, keep blocked words off the wall, give the mist to beams in the haze,
and thank the artist. The lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section
headers, sixty-one lines with words): the song's words are not in this repo."""

import hashlib
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, library, motion, songs  # noqa: F401  (the library registers every song's pictures)
from shows.tracks import warlord as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 8) -> str:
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
            self.assertGreater(len(cues), 120)
            self.assertGreaterEqual(cues[0].send_start, 0)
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

    def test_it_ends_dark_before_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION - 0.5)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual(song.TITLE, "Warlord")
        self.assertEqual(songs.BESPOKE["warlord"], "shows.tracks.warlord")

    def test_its_pictures_are_in_the_shared_kit_and_inside_its_box(self):
        self.assertEqual(set(song.MINE), {"headstone", "iron_gate", "peace_sign", "crosshair", "grave_hand"})
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=100)), 100, name)   # the kit's ±100 box


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """134.999 BPM (four to the floor, a kick every 0.444 s: not 90); the bass and kick come in on bars 0, 24, 44
        and 76 (measured at 1.79, 44.46, 80.01 and 136.90 s); the song stops at bar 108."""
        self.assertAlmostEqual(song.BPM, 134.999)
        self.assertAlmostEqual(bar(0), 1.791, places=3)
        self.assertAlmostEqual(bar(24), 44.458, delta=0.01)
        self.assertAlmostEqual(bar(44), 80.014, delta=0.01)
        self.assertAlmostEqual(bar(76), 136.903, delta=0.01)
        self.assertAlmostEqual(bar(108), song.DURATION, delta=0.05)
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
                    self.assertLessEqual(b.at - a.at, 2.2, a.label)
                    self.assertTrue(any(abs(b.at - bar(n)) < 1e-6 for n in song.DROPS), a.label)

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
        """Outside the dark before a hit and the projector's own animations (each plays for two bars)."""
        for first, last in ((24, 40), (44, 60), (76, 100)):
            near = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(near, near[1:]):
                if a.kind == show.BLACKOUT or in_builtin(a.at):
                    continue
                self.assertLessEqual(b.at - a.at, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s: {a.label}")


class Drops(unittest.TestCase):
    def test_every_drop_lands_out_of_the_dark_after_a_riser(self):
        for n in song.DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            self.assertEqual(drop.kind, show.FRAME, f"bar {n}")
            self.assertEqual(before.kind, show.BLACKOUT, f"bar {n}")
            self.assertGreaterEqual(drop.at - drop.seconds - before.at, song.BLACKOUT - 0.05, f"bar {n}")
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 2.5) < c.at < bar(n) and "riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_escalates_to_the_rainbow(self):
        stone = lambda c: c.kind == show.FRAME and "headstone" in getattr(c, "names", ())
        hits = [next(c for c in SUNG if stone(c) and bar(n) - 0.01 <= c.at < bar(n + 1)) for n in song.MOTIF]
        looks = [(tuple(sorted(colours(c))), len(c.points) // 8, c.label) for c in hits]
        self.assertEqual(len(set(looks)), len(looks))
        peak = hits[song.MOTIF.index(song.PEAK)]
        self.assertEqual(len(colours(peak)), 6)
        self.assertLess(len(hits[0].points), 70)
        self.assertTrue(all(len(c.points) > len(hits[0].points) for c in hits[2:5]))
        for n in (24, 98):                                                  # the knot on it; the bookend
            self.assertIn("knot", hits[song.MOTIF.index(n)].names, n)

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
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)

    def test_one_drop_in_three_draws_a_haze_sweep(self):
        swept = [n for n in song.DROPS if song.HAZE_SWEEPS[n]]
        self.assertEqual(swept, [24, 44])
        for n, last in ((24, 40), (44, 60)):
            self.assertTrue(any(getattr(c, "look", None) == "haze:beam_sweep" and bar(n) <= c.at < bar(last) for c in SUNG), n)


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_by_its_place(self):
        table, notes = song.slots(PAGE)
        for role in LINES:
            self.assertEqual(TABLE[role].text, line(song.PAGE[role]), role)
        self.assertEqual(notes, [])
        self.assertEqual(sorted(song.PAGE.values()), list(range(song.PAGE_LINES)))

    def test_lines_wholly_in_brackets_have_no_slot(self):
        page = "\n".join([line(0), "(" + line(99) + ")"] + [line(n) for n in range(1, song.PAGE_LINES)])
        self.assertEqual({s.role: s.text for s in song.slots(page)[0]}, {r: s.text for r, s in TABLE.items()})

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "warlord-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            self.assertTrue(all(s.text for s in song.slots()[0]))
            self.assertEqual(song.slots()[1], [])
            self.assertEqual(song.score().missed, [])

    def test_every_line_gets_a_cue_on_its_onset(self):
        """With the lyrics page and without it: every line has a cue of its own on the line's measured onset (a frame
        whole then, or a list starting then), and every frame of the line is whole while it is sung (plus a little),
        one part, on its moment. The last line before each hit is sung into the dark; the riser starts on the line
        before it; the drop's first line comes a quarter beat after the hit, whose frame is its picture."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                onset = bar(slot.bar)
                if role in song.DROPPED:
                    self.assertEqual(mine, [], role)
                    dark = [c for c in cues if c.kind == show.BLACKOUT and c.at <= onset < bar(song.DROPPED[role])]
                    self.assertTrue(dark, role)
                    self.assertFalse([c for c in cues if onset <= c.at < bar(song.DROPPED[role]) - 0.01], role)
                    continue
                self.assertTrue(mine, role)
                if role in song.HIT_LINES:
                    self.assertEqual(len(mine), 1, role)
                    self.assertAlmostEqual(mine[0].at, bar(song.HIT_LINES[role]), places=6)
                    self.assertLess(onset - mine[0].at, BEAT / 2, role)
                    self.assertIn("headstone", mine[0].names)
                    continue
                if role in song.RISEN:
                    self.assertEqual(len(mine), 1, role)
                    self.assertTrue(show.is_program(mine[0]) and "riser" in mine[0].label, role)
                    self.assertAlmostEqual(mine[0].at, onset, places=6)
                    continue
                self.assertTrue(any(abs(c.at - onset) < 0.01 for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 2) * BEAT, role)
                    for when, k, how in getattr(cue, "lands", []):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_most_lines_get_a_picture_or_a_word(self):
        drawn = [r for r in LINES if any(c.kind == show.FRAME and (getattr(c, "names", ()) or getattr(c, "text", None))
                                         for c in SUNG if getattr(c, "role", None) == r)]
        self.assertGreaterEqual(len(drawn), 40)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first cue of some lines."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(round(b, 4) // 1), round(b % 1 * 4, 2) % 4
        self.assertEqual(first("p0"), (-1, 1.0))
        self.assertEqual(first("c0"), (20, 0.25))
        self.assertEqual(first("c1"), (21, 0.5))
        self.assertEqual(first("d3"), (27, 0.5))
        self.assertEqual(first("d8"), (32, 0.25))
        self.assertEqual(first("g1"), (41, 0.0))
        self.assertEqual(first("e13"), (57, 0.5))
        self.assertEqual(first("z11"), (87, 0.5))

    def test_the_sung_words_never_look_the_same_twice(self):
        carved = [c for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertGreaterEqual(len(carved), 9)
        self.assertEqual(len({c.label.split(": its word ", 1)[1] for c in carved}), len(carved))
        titles = [c for c in OURS if getattr(c, "text", None) == song.CREDIT_TITLE and getattr(c, "role", None)]
        self.assertGreaterEqual(len(titles), 5)                         # the title: up with or without the page

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment keeps its picture."""
        target = song.key_word(TABLE["d13"].text, -1)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(all(c.names for c in cues if getattr(c, "role", None) == "d13"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_their_own_lines_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 4)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")
            self.assertIn(cue.text, [song.clean(w) for w in song.words_of(TABLE[cue.role].text)])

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
        self.assertIn("0:44.6", report)                 # drop 1's first line, bar 24 beat 0.25
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(1), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set()
        for text in song.OWN_WORDS + song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$']+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 4)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$']+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artist_is_thanked_then_the_title_at_the_end(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS + (song.CREDIT_TITLE,) and c.at > bar(99)]
            self.assertEqual([c.text for c in credits], list(song.CREDITS) + [song.CREDIT_TITLE])
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 2.0, cue.text)          # whole for 2 s, after it draws in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertGreaterEqual(cue.cnf[11], 200, cue.text)
            self.assertEqual(cues[-1].kind, show.BLACKOUT)

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 7)


class Variety(unittest.TestCase):
    """The user's standing ask: every song feels different. Library looks are tagged with their id (`look`)."""
    looks = [getattr(c, "look", None) for c in SUNG if getattr(c, "look", None)]

    def test_the_a_knot_comes_in_many_forms(self):
        knots = [i for i in self.looks if i.startswith("logo:")]
        drawn_in = [c for c in SUNG if "drawing itself in" in c.label]
        self.assertGreaterEqual(len(set(knots)) + bool(drawn_in), 4)
        self.assertEqual(len(set(knots)), len(knots))                                        # never the same one twice
        self.assertGreaterEqual(len(drawn_in), 2)                                            # brand.knot_partial
        self.assertGreaterEqual(sum("knot" in getattr(c, "names", ()) for c in SUNG), 6)       # mixed into the pictures too

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 3)
        for cue in BUILTIN:
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 1.75 * BAR - 0.01, cue.label)
        self.assertEqual(len(BUILTIN), len(song.BUILTINS))
        for cue, (a, _) in zip(BUILTIN, song.BUILTINS):
            self.assertAlmostEqual(cue.at, bar(a), places=6)

    def test_many_line_looks_and_a_whole_haze_section(self):
        lines = {i for i in self.looks if i.startswith(("geo:", "seq:", "haze:", "reel:"))}
        self.assertGreaterEqual(len(lines), 12)
        first, last = song.HAZE_BARS
        haze = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01 and c.kind != show.BLACKOUT]
        self.assertTrue(haze)
        self.assertFalse([c for c in haze if getattr(c, "names", ())])
        self.assertGreaterEqual(len([c for c in haze if getattr(c, "look", "").startswith("haze:")]), 4)
        self.assertGreaterEqual(last - first, 8)
