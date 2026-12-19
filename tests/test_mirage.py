"""The Mirage show (shows/tracks/mirage.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a frame,
no size pulse on a frame that is gone within a bar and a half), give every sung line a picture on its words, bring
the motif back on every drop, keep the rainbow for the last drop, keep the swear word and the named girl off the
wall, and thank the artists. The lyric tests use neutral placeholder text shaped like the pasted lyrics page (no
section headers; asides in brackets, some on lines of their own): the song's words are not in this repo."""

import hashlib
import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import mirage

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 43 sung lines; an aside on line 7, two lines that are only asides after it,
    one after line 15 and one after line 32."""
    out = ["# a pasted page", ""]
    for n in range(43):
        out.append(line(n) + (" (Hup)" if n == 7 else ""))
        if n == 7:
            out += ["(Hup)", "(Hup)"]
        if n in (15, 32):
            out.append("(Hup)")
    return "\n".join(out)


PAGE = page()
OURS = mirage.cues(lyrics="")              # the show with no lyrics file
SUNG = mirage.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in mirage.slots(PAGE)[0]}
LINES = ([f"a{k}" for k in range(8)] + [f"b{k}" for k in range(4)] + [f"c{k}" for k in range(4)] + [f"mc{k}" for k in range(8)] +
         [f"e{k}" for k in range(4)] + [f"tp{k}" for k in range(4)] + ["buy0", "buy1", "last"] + [f"g{k}" for k in range(8)])
bar, BAR, BEAT = mirage.bar, mirage.BAR, mirage.BEAT
DROPS = (104, 124, 140)                    # out of a blackout cue
SLAMS = (24, 48)                           # a line is sung right up to them: the drop's own frame is dark first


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
    return [c for c in cues if abs(c.at - bar(n, beat)) < tol]


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 180)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(mirage.score(PAGE).missed, [])
        self.assertEqual(mirage.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, mirage.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(mirage, name), name)
        self.assertEqual((mirage.TITLE, mirage.ARTIST), ("Mirage", "MPH, Skrillex"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("thermometer", "pastry", "mirage", "coin", "palm", "megaphone", "handbag"):
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """142.001 BPM; the bass comes back in on these bar lines."""
        self.assertAlmostEqual(mirage.BPM, 142.001)
        self.assertAlmostEqual(bar(0), 0.446, places=3)
        self.assertAlmostEqual(bar(24), 41.01, places=2)         # drop 1
        self.assertAlmostEqual(bar(48), 81.57, places=2)         # drop 2
        self.assertAlmostEqual(bar(104), 176.22, places=2)       # drop 3
        self.assertAlmostEqual(bar(124), 210.02, places=2)       # the last drop
        self.assertIn("RAINBOW", mirage.where(bar(124) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - mirage.BAR0) / (BEAT / 10)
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
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((24, 40), (48, 60), (104, 120), (124, 138), (140, 156)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")


class Drops(unittest.TestCase):
    def test_a_blackout_cue_precedes_the_downbeats_the_music_drops_into(self):
        for n in DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, dark = SUNG[i], SUNG[i - 1]
            self.assertEqual((dark.kind, drop.kind), (show.BLACKOUT, show.FRAME), f"bar {n}")
            self.assertGreaterEqual(drop.at - drop.seconds - dark.at, mirage.BLACKOUT - 0.05, f"bar {n}")

    def test_the_drops_a_line_runs_up_to_come_out_of_a_frame_that_is_dark_first(self):
        for n in SLAMS:
            drop = next(c for c in SUNG if c.kind == show.FRAME and abs(c.at - bar(n)) < 0.02)
            dark = next(i for i, p in enumerate(drop.points) if p[2]) - 1
            self.assertGreaterEqual(dark / motion.WIRE, 0.3, f"bar {n}")

    def test_the_motif_comes_back_on_every_drop_and_bigger_each_time(self):
        hits = [at(SUNG, n)[0] for n in (24, 48, 104, 124)]
        for cue in hits:
            self.assertIn("mirage sun", cue.names, cue.label)
        self.assertEqual([len(colours(c)) for c in hits][-1], 6)               # the whole rainbow, at last
        self.assertLess(max(len(colours(c)) for c in hits[:3]), 4)
        sizes = [sum(1 for p in c.points if p[2]) for c in hits]
        self.assertGreater(sizes[2], sizes[0])
        self.assertIn("mirage sun", at(SUNG, 0)[0].names)                       # it rises at the start
        self.assertTrue(any("sets" in c.label or "setting" in c.label for c in SUNG if c.at > bar(156)))   # and sets at the end

    def test_the_rainbow_waits_for_the_last_drop(self):
        peak = bar(mirage.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)


class Sung(unittest.TestCase):
    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = mirage.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len([s for s in table if s.kind == "line"]), 43)
        self.assertEqual(TABLE["a0"].text, line(0))
        self.assertEqual(TABLE["a7"].text, line(7))
        self.assertEqual(TABLE["b0"].text, line(8))
        self.assertEqual(TABLE["mc0"].text, line(16))
        self.assertEqual(TABLE["e0"].text, line(21))
        self.assertEqual(TABLE["buy0"].text, line(29))
        self.assertEqual(TABLE["mc5"].text, line(30))
        self.assertEqual(TABLE["g0"].text, line(33))
        self.assertEqual(TABLE["last"].text, line(42))
        self.assertTrue(all(s.text == "Hup" for s in table if s.kind == "adlib"))

    def test_the_real_page_fits_too_if_it_is_here(self):
        if mirage.LYRICS_FILE.is_file():
            self.assertEqual(mirage.slots()[1], [])
            self.assertEqual(mirage.score().missed, [])

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own that is whole between the line's
        measured onset and its end (plus a little), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in mirage.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names or c.text for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(onset - 0.01 <= c.at <= onset + (slot.beats + 0.6) * BEAT for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (beats after the bar line, pictures) for some lines."""
        def lands(role, cues=SUNG):
            return [(round((c.at - mirage.BAR0) / BEAT % 4, 2), c.names) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("a0"), [(2.0, ("thermometer",))])
        self.assertEqual(lands("a1"), [(0.25, ("coin",)), (2.5, ("pastry",))])
        self.assertEqual(lands("a7"), [(0.0, ("rewind arrow",))])
        self.assertEqual(lands("mc0"), [(1.75, ("megaphone",))])
        self.assertEqual(lands("mc4"), [(1.0, ("people",)), (0.0, ("rescue",))])
        self.assertEqual(lands("tp3")[0], (0.0, ("pastry",) * 4))
        self.assertEqual(lands("g0"), [(1.25, ("person",))])

    def test_the_first_line_never_looks_the_same_twice_and_the_fever_climbs(self):
        firsts = [next(c for c in SUNG if getattr(c, "role", None) == r) for r in ("a0", "a2", "a4", "a6", "b0", "b2", "c0", "c2", "e0", "e2")]
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in firsts}
        self.assertEqual(len(looks), 10)
        self.assertEqual(sum("thermometer" in c.names for c in firsts), 7)

    def test_the_answer_word_comes_back_a_new_way_each_time(self):
        role = lambda c: getattr(c, "role", None) or ""
        words = [c for c in SUNG if getattr(c, "text", None) and role(c)[:1] in "abce" and role(c).endswith(("1", "3"))]
        self.assertGreaterEqual(len(words), 7)
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in words}
        self.assertEqual(len(looks), len(words))

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead. The girl's lines (a named
        person) are pictures only, whatever the page says."""
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        target = mirage.key_word(TABLE["a1"].text)
        self.assertIn(target, shown)
        blocked = set(mirage.BLOCKED)
        mirage.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(mirage.clean(target))
            cues = mirage.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("pastry" in c.names for c in cues if getattr(c, "role", None) == "a1"))
        finally:
            mirage.BLOCKED.clear()
            mirage.BLOCKED.update(blocked)
        for cue in SUNG:
            if (getattr(cue, "role", None) or "")[:1] == "g" or getattr(cue, "role", None) in ("last", "a6", "a4", "a0"):
                self.assertIsNone(cue.text, cue.label)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in mirage.OWN_WORDS + mirage.CREDITS]
        self.assertGreaterEqual(len(mine), 8)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 80)
        self.assertGreater(len(pictures), 5 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = mirage.slot_report(PAGE, words=False)
        self.assertIn("0:21.6", report)                 # the first line, beat 3 of bar 12
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), mirage.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(mirage.OWN_WORDS)
        for text in mirage.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in mirage.CREDITS]
            self.assertEqual([c.text for c in credits], list(mirage.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.4 * BAR, cue.text)
            title = cues[-2]
            self.assertEqual(title.text, mirage.WORD)
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


if __name__ == "__main__":
    unittest.main()
