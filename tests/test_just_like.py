"""The Just Like show (shows/tracks/just_like.py): it must fit the projector, stay on the song's measured grid
(131.999 BPM, bar 0 at 1.839 s), never sit still, put ONE whole frame on the wall for every moment that has to be
seen (nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give
every sung line a picture on its first syllable, bring the motif (the hero's crest) back every time and bigger, keep
the rainbow for the peak, keep blocked words off the wall, give the opening to beams in the haze, and thank the
artist. The lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section headers,
forty-four lines): the song's words are not in this repo."""

import hashlib
import random
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, library, motion, songs
from shows.tracks import just_like as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 9) -> str:
    """Placeholder line n: `words` words, each line its own."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(song.PAGE_LINES)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = song.LINES
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
BUILTIN = [c for c in SUNG if show.is_program(c) and getattr(c, "look", "").startswith("prog:")]
CARRIED = ("c1", "r1")                     # the chorus's first call: carried by the drop's hit, whole on the downbeat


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


def in_builtin(t: float) -> bool:
    return any(bar(a) - 0.01 <= t < bar(b) - 0.01 for a, b in song.BUILTINS)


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

    def test_it_ends_dark_before_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION - 0.5)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Just Like", "MPH"))
        self.assertEqual(songs.BESPOKE["just-like"], "shows.tracks.just_like")

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """131.999 BPM; the riff comes in at bar 8, the drops land on bars 32, 48, 80 and 96, the song stops at 112."""
        self.assertAlmostEqual(song.BPM, 131.999)
        self.assertAlmostEqual(bar(-1), 0.021, places=3)
        self.assertAlmostEqual(bar(8), 16.38, places=2)
        self.assertAlmostEqual(bar(32), 60.02, places=2)
        self.assertAlmostEqual(bar(48), 89.11, places=2)
        self.assertAlmostEqual(bar(80), 147.29, places=2)
        self.assertAlmostEqual(bar(96), 176.39, places=2)
        self.assertAlmostEqual(bar(112), song.DURATION, delta=0.05)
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

    def test_the_drops_change_at_least_every_bar(self):
        """Outside the risers, the dark before a hit and the projector's own animations (each plays for two bars)."""
        for first, last in ((32, 47), (48, 64), (80, 95), (96, 104)):
            near = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(near, near[1:]):
                if "Riser" in a.label or a.kind == show.BLACKOUT or in_builtin(a.at):
                    continue
                self.assertLessEqual(b.at - a.at, BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")


class Drops(unittest.TestCase):
    def test_the_wall_goes_dark_before_the_drops_and_the_voice_leads_into_the_choruses(self):
        """Bars 32 and 80 drop out of a blackout; bars 48 and 96 (the chorus) are led in by the line sung in the
        bar of silence before them, the title on the wall, and the hit comes straight after it."""
        for n in song.DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            self.assertTrue(show.is_program(drop))
            self.assertEqual(before.kind, show.BLACKOUT)
            self.assertAlmostEqual(drop.at - before.at, 1.05)
            if n in (48, 96):
                before = SUNG[i - 2]
                self.assertGreater(SUNG[i - 1].send_start - before.at, 0.65)
                self.assertEqual(getattr(before, "role", None), {48: "c0", 96: "r0"}[n], f"bar {n}")
                self.assertEqual(before.text, song.WORD, f"bar {n}")
                self.assertAlmostEqual(before.at, bar(n - 1), places=6)

    def test_a_riser_climbs_into_every_drop(self):
        for n in song.DROPS:
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 3) < c.at < bar(n) and "Riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_escalates_to_the_rainbow(self):
        crest = lambda c: c.kind == show.FRAME and "hero_crest" in getattr(c, "names", ())
        hits = [next(c for c in SUNG if crest(c) and bar(n) - 0.01 <= c.at < bar(n + (1.5 if n == 80 else 1))) for n in song.MOTIF]
        looks = [(tuple(sorted(colours(c))), len(c.points) // 8, c.label) for c in hits]
        self.assertEqual(len(set(looks)), len(looks))
        drops = [hits[song.MOTIF.index(n)] for n in (32, 80, 96)]           # in the drops, in beams, the rainbow last
        self.assertEqual(len(colours(drops[2])), 6)
        self.assertLess(len(hits[0].points), len(drops[2].points))
        self.assertIn("knot", hits[song.MOTIF.index(32)].names)
        self.assertIn("knot", hits[-1].names)                               # the bookend: drawn in beside the knot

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
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 8)


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_by_its_place(self):
        table, notes = song.slots(PAGE)
        for role in LINES:
            self.assertEqual(TABLE[role].text, line(song.PAGE[role]), role)
        self.assertEqual(len([n for n in notes if "bridge" in n]), len(song.NOT_IN_THIS_EDIT))
        self.assertEqual(len(set(song.PAGE.values())) + len(song.NOT_IN_THIS_EDIT), song.PAGE_LINES)

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "just-like-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            self.assertTrue(all(s.text for s in song.slots()[0]))
            self.assertEqual(len([n for n in song.slots()[1] if "bridge" in n]), len(song.NOT_IN_THIS_EDIT))
            self.assertEqual(song.score().missed, [])

    def test_every_line_gets_a_picture_on_its_first_syllable(self):
        """With the lyrics page and without it: every line has a cue of its own on the line's measured onset (a
        frame whole then, or the projector's own animation starting then), and every frame of the line is whole
        while it is sung (plus a little), one part, on its moment. The chorus's first call is carried by the drop's
        hit, whole on the downbeat a beat and a quarter before the call and held through it."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names or getattr(c, "text", None) for c in mine), role)
                onset = bar(slot.bar)
                if role in CARRIED:
                    self.assertEqual(len(mine), 1, role)
                    self.assertAlmostEqual(mine[0].at, bar(int(slot.bar)), places=6, msg=role)
                    self.assertLessEqual(onset - mine[0].at, 1.5 * BEAT, role)
                    nxt = cues[cues.index(mine[0]) + 1]
                    self.assertGreater(nxt.at, onset + 0.25, role)
                    self.assertGreater(nxt.send_start, onset, role)                  # still up while the call starts
                    continue
                self.assertTrue(any(abs(c.at - onset) < 0.01 and (c.names or getattr(c, "text", None)) for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 2) * BEAT, role)
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some lines."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(round(b, 4)), round(b % 1 * 4, 2) % 4, c.names
        self.assertEqual(first("v0"), (17, 0.0, ("open_book",)))
        self.assertEqual(first("v1"), (18, 1.5, ("greek_helmet",)))
        self.assertEqual(first("v2"), (19, 3.0, ("spider_web",)))
        self.assertEqual(first("p0"), (24, 3.0, ("globe",)))
        self.assertEqual(first("p4"), (30, 0.25, ("hero_crest",)))
        self.assertEqual(first("c0"), (47, 0.0, ()))                       # the title, in the gap
        self.assertEqual(first("c2"), (49, 1.25, ("couple",)))
        self.assertEqual(first("w2"), (67, 3.0, ("lightning",)))           # the projector's own lightning
        self.assertEqual(first("e0"), (80, 1.75, ("heart",)))
        self.assertEqual(first("e2"), (88, 1.25, ()))
        self.assertEqual(first("r0"), (95, 0.0, ("shock",)))

    def test_the_title_never_looks_the_same_twice(self):
        for cues in (SUNG, OURS):
            words = [c for c in cues if getattr(c, "text", None) == song.WORD and getattr(c, "role", None)]
            self.assertEqual(len(words), 8)
            self.assertEqual(len({c.label.split("' ", 1)[1] for c in words}), 8)
            self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in words}), 8)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["v0"].text, -1)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("open_book" in c.names for c in cues if getattr(c, "role", None) == "v0" and c.at > bar(17, 2)))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up_and_most_in_italic(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 6)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")
        if song.LYRICS_FILE.is_file():                      # the real page's words: most of them in italic
            real = [c for c in song.cues() if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
            self.assertGreaterEqual(len(real), 6)
            self.assertGreater(sum("(Times Italic" in c.label for c in real), len(real) // 2)

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 45)
        self.assertGreater(len(pictures), 2 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:32.7", report)                 # the first line, bar 17 beat 0
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(1), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set()
        for text in song.OWN_WORDS + song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$']+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 8)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$']+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artist_is_thanked_then_the_title_then_the_crest_and_the_knot(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS + (song.CREDIT_TITLE,) and c.at > bar(104)]
            self.assertEqual([c.text for c in credits], list(song.CREDITS) + [song.CREDIT_TITLE])
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after it draws in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertGreaterEqual(cue.cnf[11], 200, cue.text)
            self.assertIn("hero_crest", cues[-2].names)
            self.assertIn("knot", cues[-2].names)

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 7)


class Variety(unittest.TestCase):
    """The user's standing ask: every song feels different. Library looks are tagged with their id (`look`)."""
    looks = [getattr(c, "look", None) for c in SUNG if getattr(c, "look", None)]

    def test_the_a_knot_comes_in_many_forms(self):
        knots = [i for i in self.looks if i.startswith("logo:")]
        self.assertGreaterEqual(len(set(knots)), 4)
        self.assertEqual(len(set(knots)), len(knots))                                        # never the same one twice
        drawn_in = [c for c in SUNG if "draws itself in" in c.label or "drawing themselves in" in c.label]   # brand.knot_partial
        self.assertGreaterEqual(len(drawn_in), 2)

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 3)
        for cue in BUILTIN:
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 2 * BAR - 0.01, cue.label)                 # two bars or more each
        spans = [((c.at - song.BAR0) / BAR, (SUNG[SUNG.index(c) + 1].at - song.BAR0) / BAR) for c in BUILTIN]
        self.assertEqual(len(spans), len(song.BUILTINS))
        for (a, b), (x, y) in zip(spans, song.BUILTINS):
            self.assertAlmostEqual(a, x, places=3)
            self.assertAlmostEqual(b, y, places=3)

    def test_a_wide_range_of_line_looks(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.split(":")[0] in ("geo", "seq", "haze", "reel")}), 12)

    def test_nothing_reserved_for_other_shows(self):
        for i in self.looks:
            self.assertNotIn("reserved", library.get(i).base, i)

    def test_the_opening_is_beams_in_the_haze(self):
        """Nine bars with no picture on the wall: only haze, reel and logo looks and beam lists."""
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        cues = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
        self.assertGreaterEqual(len(cues), 8)
        for cue in cues:
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "").split(":")[0] in ("haze", "reel", "logo"), cue.label)
                self.assertFalse(getattr(cue, "text", None) or getattr(cue, "role", None), cue.label)

    def test_each_drop_draws_its_haze_sweep_reproducibly(self):
        ends = dict(zip(song.DROPS, song.DROPS[1:] + (104,)))
        for n in song.DROPS:
            self.assertEqual(song.HAZE_SWEEPS[n], random.Random(f"just-like:{n}").random() < 1 / 3)
            sweeps = [c for c in SUNG if "haze sweep" in c.label and bar(n) <= c.at < bar(ends[n])]
            self.assertEqual(bool(sweeps), song.HAZE_SWEEPS[n], n)

    def test_no_beam_crosses_a_word(self):
        """The rules and rays round a word stay clear of its letters: no lit segment that is not part of the
        lettering passes through the box the letters fill."""
        for cue in SUNG:
            if cue.kind != show.FRAME or not getattr(cue, "text", None):
                continue
            pts = cue.points
            for a, b in zip(pts, pts[1:]):
                if not b[2]:
                    continue
                long_ = abs(a[0] - b[0]) + abs(a[1] - b[1]) > 200       # a beam or a rule, not a letter's stroke
                if long_:
                    self.assertFalse(abs(a[1]) < 60 and abs(b[1]) < 60 and min(a[0], b[0]) < -100 < 100 < max(a[0], b[0]),
                                     cue.label)


if __name__ == "__main__":
    unittest.main()
