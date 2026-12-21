"""The Deeper (Rudimental Remix) show (shows/tracks/deeper_rudimental_remix.py): it must fit the projector, stay on
the song's measured grid (165 BPM, not the 110 the playlist analysis read), never sit still, put ONE whole frame on
the wall for every moment that has to be seen (nothing timed by waits inside a frame, no size pulse on a frame that
is gone within a bar and a half), give every sung line a picture on its words, bring the motif back bigger on every
hit, keep the rainbow for the last drop, keep blocked words off the wall, and thank the artists. The lyric tests use
neutral placeholder text shaped like the pasted lyrics page (no section headers, sixty lines of which the remix
sings the first ten): the song's words are not in this repo."""

import hashlib
import re
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import deeper_rudimental_remix as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 6) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(60)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = [f"v{k}" for k in range(6)] + [f"p{k}" for k in range(4)]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = (40, 56, 88, 100)                  # the spiral on every hit, bigger and hotter each time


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


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 150)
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
        self.assertEqual((song.TITLE, song.ARTIST), ("Deeper - Rudimental Remix", "Disclosure, Leon Thomas, Rudimental"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("bed", "snooze", "cloud", "anchor", "air_bubbles", "wings", "peek"):
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """164.99 BPM (the analysis's 110 is the dotted-quarter kick); the sub comes in on these bar lines."""
        self.assertAlmostEqual(song.BPM, 164.99)
        self.assertAlmostEqual(bar(0), 0.085, places=3)
        self.assertAlmostEqual(bar(40), 58.27, places=2)         # drop 1
        self.assertAlmostEqual(bar(88), 128.09, places=2)        # the crash
        self.assertAlmostEqual(bar(100), 145.55, places=2)       # drop 2
        self.assertIn("RAINBOW", song.where(bar(100) + 0.1))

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
    def test_the_wall_is_never_dark_for_long_except_before_a_drop_and_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:-1]):
                if a.kind == show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)

    def test_nothing_holds_longer_than_two_bars(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                builtin = all(sc.group.startswith("animation") for sc in cue.scenes)   # the projector's own animations play by themselves
                self.assertTrue(builtin or motion.moves(cue.scenes), cue.label)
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
                    elif getattr(cue, "keep", False):
                        self.assertTrue(cue.cnf[11] >= 180 or any(v >= 128 for v in cue.cnf[6:11]), cue.label)
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_no_frame_merely_drifts(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and not getattr(cue, "look", None) and not any(v >= 128 for v in cue.cnf[6:11]):
                self.assertGreaterEqual(cue.cnf[11], song.WARP_FLOOR, cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((40, 72), (88, 95), (100, 120)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")

    def test_beams_play_through_more_than_a_third_of_the_song(self):
        lists = [c for c in SUNG if show.is_program(c)]
        self.assertGreaterEqual(len(lists), 60)


class Drops(unittest.TestCase):
    def test_a_blackout_cue_precedes_the_downbeats_the_music_drops_into(self):
        attacks = []
        for n in song.DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, dark = SUNG[i], SUNG[i - 1]
            self.assertEqual(dark.kind, show.BLACKOUT, f"bar {n}")
            self.assertTrue(show.is_program(drop), f"bar {n}")
            self.assertGreaterEqual(drop.at - dark.at, song.BLACKOUT, f"bar {n}")
            attacks.append((drop.scenes[1].group, drop.scenes[1].picture))
        self.assertEqual(attacks, [("lines", motion.STAR12), ("lines", motion.WEDGES), ("arcs", motion.SUN)])

    def test_the_motif_comes_back_on_every_hit_hotter_each_time(self):
        hits = [at(SUNG, n, 2 if n in song.DROPS else 0)[0] for n in MOTIF]
        for cue in hits:
            self.assertIn("spiral", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1])), 6)                     # the whole rainbow, at last
        self.assertLess(max(len(colours(c)) for c in hits[:-1]), 4)
        self.assertEqual(len({tuple(sorted(colours(c))) for c in hits}), 4)
        self.assertIn("spiral", at(SUNG, 5)[0].names)                    # far off in the intro

    def test_the_rainbow_waits_for_the_last_drop(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) or many(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)

    def test_every_vocal_fill_is_a_strobe(self):
        for n in song.FILLS:
            cue = next(c for c in SUNG if show.is_program(c) and abs(c.at - bar(n)) < 0.02)
            self.assertTrue(any(s.group == "dots" for s in cue.scenes), cue.label)


class Literal(unittest.TestCase):
    """Where a line names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_wave_gets_a_surfer_riding_it(self):
        for cues in (SUNG, OURS):
            mine = [c for c in cues if c.kind == show.FRAME and bar(58) - 0.01 <= c.at < bar(59)]
            self.assertEqual([c.names for c in mine], [("surfer",), ("surfer",)])

    def test_the_fill_about_swimming_down_is_a_diver_going_deep(self):
        for cues in (SUNG, OURS):
            mine = [c for c in cues if bar(song.SWIM) - 0.01 <= c.at < bar(song.SWIM + 1)]
            self.assertEqual([c.names for c in mine], [("swimmer",), ("swimmer",)])
            self.assertGreaterEqual(mine[1].cnf[6], 128)                                 # turning as it sinks


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len(set(knots)))
        peak = bar(song.PEAK) - 0.01
        for c in SUNG:
            if getattr(c, "look", None) == "logo:knot_rainbow":
                self.assertGreater(c.at, peak)

    def test_the_projectors_own_animations_get_big_moments(self):
        progs = self.looks("prog:")
        self.assertGreaterEqual(len(set(progs)), 2)

    def test_the_line_looks_are_many(self):
        self.assertGreaterEqual(len(set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:"))), 12)

    def test_the_breakdown_gives_ten_bars_to_the_haze_with_no_picture(self):
        for cues in (SUNG, OURS):
            mine = [c for c in cues if bar(74) - 0.01 <= c.at < bar(84) - 0.01]
            self.assertEqual(len(mine), 10)
            for c in mine:
                self.assertTrue(c.look.startswith("haze:"), c.label)
                self.assertFalse(getattr(c, "names", ()), c.label)
                self.assertLessEqual(len(c.points), 60, c.label)                     # few points, long lines

    def test_a_drop_gets_a_haze_sweep_one_time_in_three_by_a_seeded_roll(self):
        import random
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROPS if random.Random(f"deeper-rudimental-remix:{n}").random() < 1 / 3))
        rolls = [n for slug in ("a", "b", "c", "d", "e", "f", "g", "h", "i", "j") for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 30)                                         # sometimes, not always

    def test_every_drop_can_take_its_haze_sweep(self):
        kept = song.HAZE_DROPS
        song.HAZE_DROPS = song.DROPS
        try:
            self.assertEqual(song.score(PAGE).missed, [])
            sweeps = [c for c in song.cues(lyrics=PAGE) if (getattr(c, "look", None) or "").startswith("haze:") and c.at > bar(84)]
            self.assertEqual(len(sweeps), 2)                                         # the crash and drop 2
            sweeps = [c for c in song.cues(lyrics=PAGE) if (getattr(c, "look", None) or "").startswith("haze:") and c.at < bar(72)]
            self.assertEqual(len(sweeps), 1)                                         # drop 1
        finally:
            song.HAZE_DROPS = kept


class Sung(unittest.TestCase):
    def test_the_first_ten_lines_of_the_page_are_the_ones_sung(self):
        table, notes = song.slots(PAGE)
        self.assertEqual([TABLE[r].text for r in LINES], [line(n) for n in range(10)])
        self.assertEqual(len(notes), 50)
        self.assertTrue(all("no vocal phrase left" in n for n in notes))

    def test_default_captions_are_sparse_and_bar_pinned(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "deeper-rudimental-remix-captions.txt")
        target = TABLE["p1"]
        with patch.object(song, "lyrics_source", return_value=f"bar {target.bar}: SKY"):
            table, notes = song.slots()
            self.assertEqual(notes, [])
            self.assertEqual([s.role for s in table if s.text], [target.role])
            self.assertEqual(song.slots(song.lyrics_source()), (table, notes))
            self.assertEqual([c.text for c in song.cues() if getattr(c, "role", None) == target.role
                              and getattr(c, "text", None)], ["SKY"])
        if song.LYRICS_FILE.is_file():
            self.assertEqual(song.slots()[1], [])
            self.assertEqual(song.score().missed, [])

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own that is whole between the line's
        measured onset and its end (plus a little), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(abs(c.at - onset) < 0.01 for c in mine), role)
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
            return int(b), round(b % 1 * 4, 2), c.names
        self.assertEqual(first("v0"), (8, 1.25, ("person", "sparkle")))
        self.assertEqual(first("v1"), (8, 3.75, ("air_bubbles",)))
        self.assertEqual(first("v3"), (12, 1.25, ("eye", "door")))
        self.assertEqual(first("p0"), (16, 2.0, ("cloud",)))
        self.assertEqual(first("p2"), (20, 0.6, ("bolt",)))
        self.assertEqual(first("p3"), (22, 2.0, ("snooze",)))

    def test_the_title_word_always_reads(self):
        """One copy of the word, in a sans font, with the points it needs: never thinned past reading."""
        self.assertGreaterEqual(song.WORD_POINTS, motion.cost(song.WORD, "Futural"))
        scored = song.score(PAGE)
        for cue in [c for c in SUNG if getattr(c, "text", None) == song.WORD][1:5]:
            self.assertGreaterEqual(scored.room(cue.at), song.WORD_POINTS, cue.label)    # it is never thinned
            self.assertGreaterEqual(len(cue.points), motion.cost(song.WORD, "Futural"), cue.label)
            self.assertNotIn("double", cue.label)
            self.assertNotIn("Roman", cue.label)

    def test_the_title_word_never_looks_the_same_twice(self):
        words = [c for c in SUNG if getattr(c, "text", None) == song.WORD]
        self.assertEqual(len(words), 6)
        self.assertEqual(len({c.label.split("' ", 1)[1] for c in words}), 6)
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in words}), 6)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["p1"].text)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("stopwatch" in c.names for c in cues if getattr(c, "role", None) == "p1"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 5)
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
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:12.2", report)                 # the first line, bar 8 beat 1.25
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.OWN_WORDS)
        for text in song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after 1 s drawing in
                self.assertGreaterEqual(len(cue.points), 70, cue.text)
                self.assertTrue(cue.cnf[5] and cue.cnf[11] >= 200, cue.text)          # breathing and swaying
                fan_top = max(p[1] for p in song.credit_fans(("white", "white")))       # the beams stay under the name
                name = [p for p in cue.points if p[2] and p[1] > fan_top]
                self.assertGreaterEqual(len(name), 40, cue.text)
                self.assertGreater(min(p[1] for p in name), fan_top + 20, cue.text)
            title = cues[-2]
            self.assertEqual(title.text, song.WORD)
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


if __name__ == "__main__":
    unittest.main()
