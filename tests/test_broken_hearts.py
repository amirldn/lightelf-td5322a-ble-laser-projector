"""The Broken Hearts show (shows/tracks/broken_hearts.py): it must fit the projector, stay on the song's measured
grid, never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits
inside a frame, no size pulse on a frame that is gone within a bar and a half), give every sung line a picture
while it is sung, break the heart a new way on every pass of the hook, keep the rainbow for the last hook, keep
blocked words off the wall, and thank the artists. The lyric tests use neutral placeholder text shaped like the
pasted lyrics page (no section headers; an aside in brackets on the hook's last line, the second and third time):
the song's words are not in this repo."""

import hashlib
import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import broken_hearts as bh

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 81 sung lines, an aside on lines 39 and 72 (the hook's last line, twice)."""
    out = ["# a pasted page", ""]
    for n in range(81):
        out.append(line(n) + (" (Hup)" if n in (39, 72) else ""))
    return "\n".join(out)


PAGE = page()
OURS = bh.cues(lyrics="")                 # the show with no lyrics file
SUNG = bh.cues(lyrics=PAGE)               # the show with a page of lines
TABLE = {s.role: s for s in bh.slots(PAGE)[0]}
LINES = ([f"hook0.{i}" for i in range(9)] + [f"cc{i}" for i in range(22)] + [f"hook1.{i}" for i in range(9)] +
         [f"jorja0.{i}" for i in range(8)] + [f"sk{i}" for i in range(16)] + [f"hook2.{i}" for i in range(9)] +
         [f"jorja1.{i}" for i in range(8)])
bar, BAR, BEAT = bh.bar, bh.BAR, bh.BEAT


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
        self.assertEqual(bh.score(PAGE).missed, [])
        self.assertEqual(bh.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, bh.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(bh, name), name)
        self.assertEqual(bh.ARTIST, "Skepta, Central Cee, Jorja Smith")

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("smartphone", "wristwatch", "gem", "champagne", "clover", "race_car", "cash", "scales", "gamepad", "airliner"):
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """135 BPM; the bass comes in from nothing on bar 18 and back after the cut on bar 98."""
        self.assertAlmostEqual(bh.BPM, 135.0)
        self.assertAlmostEqual(bar(0), 0.080, places=3)
        self.assertAlmostEqual(bar(18), 32.08, places=2)
        self.assertAlmostEqual(bar(98), 174.30, places=2)
        self.assertIn("RAINBOW", bh.where(bar(98) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - bh.BAR0) / (BEAT / 10)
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
        for cues in (SUNG, OURS):
            for cue in cues:
                if cue.slack is not None:
                    self.assertGreaterEqual(cue.slack, 0.08, cue.label)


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

    def test_something_new_at_least_every_bar_and_a_half_while_anyone_sings(self):
        ats = [c.at for c in SUNG if bar(2) <= c.at <= bar(130)]
        for a, b in zip(ats, ats[1:]):
            self.assertLessEqual(b - a, 1.8 * BAR, f"{bh.where(a)}")


class Motif(unittest.TestCase):
    def test_the_beat_comes_in_out_of_a_blackout(self):
        attacks = []
        for n in bh.DROPS:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n, bh.DROP_BEAT)) < 1e-6)
            drop, dark = SUNG[i], SUNG[i - 1]
            self.assertEqual(dark.kind, show.BLACKOUT, f"bar {n}")
            self.assertTrue(show.is_program(drop), f"bar {n}")
            self.assertGreaterEqual(drop.at - dark.at, bh.BLACKOUT, f"bar {n}")
            attacks.append((drop.scenes[1].group, drop.scenes[1].picture))
        self.assertEqual(attacks, [("lines", motion.SHARDS), ("arcs", motion.SUN)])

    def test_a_riser_runs_into_the_peak(self):
        riser = [c for c in SUNG if show.is_program(c) and bar(96) < c.at < bar(98) and "riser" in c.label]
        self.assertEqual(len(riser), 1)

    def test_the_heart_is_drawn_first_and_comes_back_at_every_turn(self):
        self.assertIn("heart", at(SUNG, 1)[0].label)
        for n in bh.DROPS:
            self.assertIn("heart", at(SUNG, n, 2)[0].names)
        self.assertEqual(len(colours(at(SUNG, 98, 2)[0])), 6)                 # whole again, every colour, at the peak
        self.assertLess(len(colours(at(SUNG, 18, 2)[0])), 4)

    def test_the_title_line_breaks_the_heart_a_new_way_each_pass(self):
        title = [c for c in SUNG if getattr(c, "role", None) in ("hook0.7", "hook1.7", "hook2.7")]
        self.assertEqual(len(title), 6)
        self.assertTrue(all("heart" in c.names or "broken heart" in c.names for c in title))
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in title}
        self.assertEqual(len(looks), 6)
        self.assertEqual([c.text for c in title if c.text], ["BROKEN", "HEARTS", "HEARTS", "HEARTS"])

    def test_the_end_answers_the_start(self):
        late = [c for c in SUNG if c.kind == show.FRAME and c.at > bar(128)]
        self.assertTrue(any("drift apart" in c.label for c in late))
        self.assertTrue(any("mends" in c.label for c in late))

    def test_the_rainbow_waits_for_the_last_hook(self):
        peak = bar(bh.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 10)


class Sung(unittest.TestCase):
    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = bh.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len([s for s in table if s.kind == "line"]), 81)
        self.assertEqual(TABLE["hook0.0"].text, line(0))
        self.assertEqual(TABLE["cc0"].text, line(9))
        self.assertEqual(TABLE["hook1.0"].text, line(31))
        self.assertEqual(TABLE["jorja0.0"].text, line(40))
        self.assertEqual(TABLE["sk0"].text, line(48))
        self.assertEqual(TABLE["hook2.8"].text, line(72))
        self.assertEqual(TABLE["jorja1.7"].text, line(80))
        self.assertTrue(all(s.text == "Hup" for s in table if s.kind == "adlib"))

    def test_the_real_page_fits_too_if_it_is_here(self):
        if bh.LYRICS_FILE.is_file():
            self.assertEqual(bh.slots()[1], [])
            self.assertEqual(bh.score().missed, [])

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own that is whole between the line's
        measured onset and its end (plus a little), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in bh.slots("")[0]})):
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
        """Pinned, so rework cannot drift them: (beats after the bar line, pictures) of the first frame of some lines."""
        def first(role, cues=SUNG):
            c = next(c for c in cues if getattr(c, "role", None) == role)
            return round((c.at - bh.BAR0) / BAR, 3), c.names
        self.assertEqual(first("hook0.0"), (2.188, ("dancer",)))
        self.assertEqual(first("hook0.7"), (14.25, ("heart",)))
        self.assertEqual(first("cc0"), (18.5, ("heart", "hands")))
        self.assertEqual(first("cc5"), (23.5, ("smartphone",)))
        self.assertEqual(first("jorja0.0"), (58.625, ("heart",)))
        self.assertEqual(first("jorja0.2"), (62.062, ("smartphone",)))
        self.assertEqual(first("sk2"), (78.25, ("clover",)))
        self.assertEqual(first("sk9"), (87.875, ("race_car",)))
        self.assertEqual(first("jorja1.7"), (129.0, ("broken heart",)))

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        target = bh.key_word(TABLE["hook1.3"].text)
        self.assertIn(target, shown)
        blocked = set(bh.BLOCKED)
        bh.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(bh.clean(target))
            cues = bh.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("champagne" in c.names for c in cues if getattr(c, "role", None) == "hook1.3"))
        finally:
            bh.BLOCKED.clear()
            bh.BLOCKED.update(blocked)
        self.assertIsNone(bh.clean("entr\u00e9es"))           # a word the laser's font cannot spell stays off too

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in bh.OWN_WORDS + bh.CREDITS + (" ".join(bh.WORDS),)]
        self.assertGreaterEqual(len(mine), 10)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 100)
        self.assertGreater(len(pictures), 6 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = bh.slot_report(PAGE, words=False)
        self.assertIn("0:04.0", report)                 # the first line, bar 2 beat 0.75
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), bh.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(bh.OWN_WORDS)
        for text in bh.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 5)
        for text in texts:
            for w in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(w, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in bh.CREDITS]
            self.assertEqual([c.text for c in credits], list(bh.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.2 * BAR, cue.text)          # over two seconds each
            title = cues[-2]
            self.assertEqual(title.text, " ".join(bh.WORDS))
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
