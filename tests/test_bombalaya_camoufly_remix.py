"""The Bombalaya (camoufly Remix) show (shows/tracks/bombalaya_camoufly_remix.py): it must fit the projector, stay on
the song's measured grid (132 BPM, bar one at 0.932 s), never sit still, put ONE whole frame on the wall for every
moment that has to be seen (nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar
and a half), give every sung line a picture on its words, bring the motif (the breaker) back on every hit, keep the
rainbow for the last drop, keep blocked words off the wall, and thank the artists. The lyric tests use neutral
placeholder text shaped like the pasted lyrics page (no section headers, thirty-one lines of which the remix sings
fifteen): the song's words are not in this repo."""

import hashlib
import random
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, library, motion, songs
from shows.tracks import bombalaya_camoufly_remix as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 5) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(31)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = song.LINES
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT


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

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Bombalaya - camoufly Remix", "DNMO, Wolfy Lights, camoufly"))
        self.assertEqual(songs.BESPOKE["bombalaya-camoufly-remix"], "shows.tracks.bombalaya_camoufly_remix")

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("breaker", "bonfire", "spirit", "hand_drum"):
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """132.001 BPM; the sub comes in on bar 13, cuts out on beat 4 of bar 44, and is back for bar 53."""
        self.assertAlmostEqual(song.BPM, 132.001)
        self.assertAlmostEqual(bar(0), 0.932, places=3)
        self.assertAlmostEqual(bar(13), 24.568, places=2)        # drop 1
        self.assertAlmostEqual(bar(44, 3), 82.30, places=2)      # the bass cuts out
        self.assertAlmostEqual(bar(53), 97.295, places=2)        # drop 2
        self.assertIn("RAINBOW", song.where(bar(53) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - song.BAR0) / (BEAT / 4)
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

    def test_every_send_keeps_a_little_slack(self):
        for cue in SUNG:
            if cue.slack is not None:
                self.assertGreaterEqual(cue.slack, 0.0, cue.label)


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
            if show.is_program(cue) and not getattr(cue, "look", "").startswith("prog:"):   # the projector's own animations move by themselves
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_in_the_drops_every_picture_turns_and_every_word_sways(self):
        for cues in (SUNG, OURS):
            for cue in cues:
                b = (cue.at - song.BAR0) / BAR
                if cue.kind == show.FRAME and any(first <= b < last for first, last, _ in song.LIVELY):
                    if getattr(cue, "text", None):
                        self.assertGreaterEqual(cue.cnf[11], 150, cue.label)
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((13, 44), (53, 64)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")

    def test_beams_play_through_the_song(self):
        lists = [c for c in SUNG if show.is_program(c)]
        self.assertGreaterEqual(len(lists), 40)


class Drops(unittest.TestCase):
    def test_both_bass_hits_precede_the_breaker(self):
        for cues in (SUNG, OURS):
            for n, answer in ((13, .03), (53, .25)):
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n, -.5)) < .001)
                dark, flash, wave = cues[i - 1:i + 2]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertAlmostEqual(flash.at - dark.at, song.BLACKOUT)
                self.assertTrue(show.is_program(flash))
                steps = flash.scenes[1:] + flash.scenes[:1]
                self.assertEqual(steps[0].picture, motion.STAR8)
                strike = next(j for j, sc in enumerate(steps) if sc.group == "dots") + 1
                self.assertEqual(steps[strike].picture, motion.STAR12)
                second = flash.at + sum(sc.seconds for sc in steps[:strike])
                self.assertAlmostEqual(second, bar(n) + answer, delta=.05)
                self.assertGreater(wave.send_start, second + .15)
                self.assertIn("breaker", wave.names)

    def test_a_riser_climbs_into_every_drop(self):
        for n in song.DROPS:
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 4) < c.at < bar(n) and "Riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_peaks_in_the_rainbow(self):
        hits = [next(c for c in SUNG if c.kind == show.FRAME and "breaker" in getattr(c, "names", ()) and bar(n) - 0.01 <= c.at < bar(n + 1.5))
                for n in song.MOTIF]
        looks = [tuple(sorted(colours(c))) for c in hits]
        self.assertEqual(len(set(looks)), len(looks) - 1 if looks[0] == looks[-1] else len(looks))
        peak = hits[song.MOTIF.index(song.PEAK)]
        self.assertEqual(len(colours(peak)), 6)
        for n in song.DROPS:                                            # on the drops it sits inside thirty beams
            self.assertGreaterEqual(len(hits[song.MOTIF.index(n)].points), 45, n)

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


class Sung(unittest.TestCase):
    def test_the_lines_the_remix_sings_are_the_first_fifteen_of_the_page(self):
        table, notes = song.slots(PAGE)
        self.assertEqual([TABLE[r].text for r in LINES], [line(n) for n in range(15)])
        self.assertEqual(len(notes), 16)
        self.assertTrue(all("no vocal phrase left" in n for n in notes))

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "bombalaya-camoufly-remix-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            self.assertTrue(all(s.text for s in song.slots()[0]))
            self.assertEqual(song.score().missed, [])

    def test_every_sung_line_gets_a_picture_on_its_first_syllable(self):
        """With the lyrics page and without it: every line has a frame of its own whole on the line's measured onset,
        and every frame of the line is whole while it is sung (plus a little), one part, on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names for c in mine), role)
                onset = bar(slot.bar)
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
        self.assertEqual(first("i0"), (0, 2.25, ("couple",)))
        self.assertEqual(first("i1"), (5, 1.0, ("eye",)))
        self.assertEqual(first("i4"), (11, 0.75, ("spiral",)))
        self.assertEqual(first("c0"), (29, 1.0, ("bonfire",)))
        self.assertEqual(first("c1"), (31, 0.0, ("spirit", "bonfire")))
        self.assertEqual(first("c3"), (35, 1.0, ("dancer",)))
        self.assertEqual(first("b0"), (47, 0.5, ("swaying beams",)))       # the break is beams in the haze, no picture
        self.assertEqual(first("b1"), (51, 1.0, ("cone of light",)))

    def test_the_title_word_never_looks_the_same_twice(self):
        words = [c for c in SUNG if getattr(c, "text", None) == song.WORD]
        self.assertEqual(len(words), 6)
        self.assertEqual(len({c.label.split("' ", 1)[1] for c in words}), 6)
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in words}), 6)
        self.assertEqual(len([c for c in OURS if getattr(c, "text", None) == song.WORD]), 6)     # our own word: there without the page too

    def test_the_word_about_the_sea_never_looks_the_same_twice(self):
        said = [c for c in SUNG if getattr(c, "text", None) and c.role in ("i0", "i3")]
        self.assertEqual(len(said), 2)
        self.assertEqual(len({c.label for c in said}), 2)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["c1"].text)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("spirit" in c.names for c in cues if getattr(c, "role", None) == "c1" and c.at > bar(31, 1)))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 7)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 30)               # the break is beams in the haze, no picture
        self.assertGreater(len(pictures), 2 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:02.0", report)                 # the first line, bar 0 beat 2.25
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
            self.assertIn("breaker", title.names)                                     # the swell of the intro, answered

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


class Variety(unittest.TestCase):
    """The user's standing ask: every song feels different. Library looks are tagged with their id (`look`)."""
    looks = [getattr(c, "look", None) for c in SUNG if getattr(c, "look", None)]

    def test_the_a_knot_comes_in_many_forms(self):
        knots = {i for i in self.looks if i.startswith("logo:")}
        self.assertGreaterEqual(len(knots), 4)
        drawn_in = [c for c in SUNG if "draws itself in" in c.label]                # brand.knot_partial, in the intro
        self.assertTrue(drawn_in)

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 2)

    def test_a_wide_range_of_line_looks(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.split(":")[0] in ("geo", "seq", "haze", "reel")}), 8)

    def test_nothing_reserved_for_other_shows(self):
        for i in self.looks:
            self.assertNotIn("reserved", library.get(i).base, i)

    def test_the_break_is_beams_in_the_haze(self):
        """Eight bars with no picture on the wall: only haze looks, beam lists and the riser."""
        for cue in (c for c in SUNG if bar(45) - 0.01 <= c.at < bar(53) - 2.5):
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "").startswith("haze:"), cue.label)
                self.assertFalse(getattr(cue, "text", None), cue.label)

    def test_each_drop_draws_its_haze_sweep_reproducibly(self):
        for n in song.DROPS:
            self.assertEqual(song.HAZE_SWEEPS[n], random.Random(f"bombalaya-camoufly-remix:{n}").random() < 1 / 3)
            sweeps = [c for c in SUNG if "haze sweep" in c.label and bar(n) <= c.at < bar(n + 12)]
            self.assertEqual(bool(sweeps), song.HAZE_SWEEPS[n], n)


if __name__ == "__main__":
    unittest.main()
