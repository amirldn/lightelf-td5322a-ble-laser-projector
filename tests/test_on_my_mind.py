"""The On My Mind show (shows/tracks/on_my_mind.py): it must fit the projector, stay on the song's measured grid,
never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a
frame, no size pulse on a frame that is gone within a bar and a half), give every scored line a picture on its
words and never the same one twice, bring the head back on both drops and bigger each time, keep the rainbow for the
peak, and thank the artist, then the title. The lyric tests use neutral placeholder text shaped like the pasted
lyrics page (no section headers): the song's words are not in this repo."""

import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import on_my_mind as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` words."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 43 short sung lines, one with an aside."""
    rows = [line(n, 3 + n % 3) for n in range(43)]
    rows[6] += " (Hup)"
    return "\n".join(["# a pasted page", ""] + rows)


PAGE = page()
OURS = song.cues(lyrics="")              # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
PROG_SPANS = [(bar(n, b), bar(n, b) + 2 * BAR) for n, b in song.PROGS]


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
            self.assertGreater(len(cues), 90)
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
        self.assertEqual((song.TITLE, song.ARTIST), ("On My Mind", "Shift K3Y"))

    def test_its_pictures_are_in_the_shared_kit_and_its_box(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 60, name)
                reach = max(abs(v) for _, stroke in icons.ICONS[name].draw(k) for p in stroke for v in p)
                self.assertLessEqual(reach, 100, f"{name} {k}")

    def test_the_lyrics_page_is_found_where_the_songs_live(self):
        self.assertEqual(song.LYRICS_FILE.parent.name, "music")
        self.assertEqual(song.LYRICS_FILE.name, "on-my-mind-lyrics.txt")
        self.assertTrue((song.LYRICS_FILE.parent.parent / "shows" / "tracks").is_dir())
        self.assertTrue((song.LYRICS_FILE.parent.parent / "shows" / "songs.py").is_file())


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """135.008 BPM from 0.140 s; the bass comes in on bars 16 and 48 and leaves on bars 40 and 72."""
        self.assertAlmostEqual(song.BPM, 135.008)
        self.assertAlmostEqual(bar(0), 0.140, places=3)
        self.assertAlmostEqual(bar(16), 28.58, places=2)
        self.assertAlmostEqual(bar(40), 71.25, places=2)
        self.assertAlmostEqual(bar(48), 85.47, places=2)
        self.assertAlmostEqual(bar(72), 128.13, places=2)
        self.assertEqual(song.DROPS, (16, 48))
        self.assertIn("RAINBOW", song.where(bar(song.PEAK) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                sixteenths = (cue.at - song.BAR0) / (BEAT / 4)
                self.assertAlmostEqual(sixteenths, round(sixteenths), places=3, msg=cue.label)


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
            for a, b in zip(cues, cues[1:]):
                if b.kind == show.FRAME:
                    self.assertGreaterEqual(b.send_start - a.at, motion.SEND_GAP + 0.05, b.label)


class Moves(unittest.TestCase):
    def test_the_wall_is_never_dark_for_long_except_before_a_drop_and_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.BLACKOUT and a.at > 0 and a.label != "end":
                    self.assertIn("blackout before bar", a.label)
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)

    def test_nothing_holds_longer_than_two_bars_before_the_credits(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                if a.kind != show.BLACKOUT and a.at < bar(72):
                    self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):           # the projector's own animations move by themselves
                self.assertTrue(motion.moves(cue.scenes) or getattr(cue, "look", "").startswith("prog:"), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_quatrains_change_at_least_every_bar(self):
        for first, last in song.LINE_DENSE:
            span = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last + 1) + 0.01]
            for a, b in zip(span, span[1:]):
                self.assertLessEqual(b.at - a.at, 1.1 * BAR, f"bars {first}-{last} at {a.at:.1f}s")

    def test_thought_loops_go_round_in_circles(self):
        """The signature: beam lists that orbit the room on both axes at once while they turn, and loops of light."""
        loops = [c for c in SUNG if show.is_program(c) and "THOUGHT LOOPS" in c.label and "look" not in vars(c)]
        self.assertGreaterEqual(len(loops), 10)
        for cue in loops:
            self.assertTrue(all(s.channels.get("hmove", 0) >= 128 and s.channels.get("vmove", 0) >= 128
                                for s in cue.scenes if s.channels.get("color") is not None), cue.label)
        self.assertGreaterEqual(sum("THOUGHT LOOPS" in c.label and getattr(c, "look", "").startswith("geo:") for c in SUNG), 2)


class Drops(unittest.TestCase):
    def test_every_drop_lands_out_of_the_dark_after_a_riser(self):
        for n in song.DROPS:
            i = next(i for i, c in enumerate(SUNG) if c.kind == show.FRAME and abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            self.assertEqual(before.kind, show.BLACKOUT, f"bar {n}")
            self.assertGreaterEqual(drop.at - drop.seconds - before.at, song.BLACKOUT - 0.05, f"bar {n}")
            self.assertIn("Riser", SUNG[i - 2].label, f"bar {n}")

    def test_the_head_comes_back_bigger_each_time(self):
        """The motif: the head in profile, in more beams every time, the rainbow at the peak, then the answer."""
        heads = [c for c in SUNG if "thinking_head" in (getattr(c, "names", None) or ())]
        self.assertGreaterEqual(len(heads), 7)
        counts = [int(re.search(r"in (\w+(?:-\w+)?) (?:long )?beams", c.label) and
                      {"twelve": 12, "sixteen": 16, "twenty-four": 24, "twenty-eight": 28, "thirty-two": 32}
                      [re.search(r"in (\w+(?:-\w+)?) (?:long )?beams", c.label).group(1)] or 0) for c in heads if "beams" in c.label]
        self.assertEqual(counts, sorted(counts))
        self.assertEqual(counts[-1], 32)
        hits = [next(c for c in at(SUNG, n) if c.kind == show.FRAME) for n in song.DROPS]
        for cue in hits:
            self.assertIn("thinking_head", cue.names, cue.label)
            self.assertIn("knot", cue.names, cue.label)                                 # the A-Knot with it
        self.assertEqual(len(colours(hits[-1]) - {art.COLORS["white"]}), 6)           # the whole rainbow, at last
        self.assertTrue(any("thought bubbles rising" in c.label for c in heads if c.at < bar(4)))      # alone at the start
        self.assertTrue(any("THE ANSWER" in c.label for c in heads if c.at > bar(68)))                  # facing at the end

    def test_the_dart_misses_then_finds_the_bullseye_at_the_peak(self):
        darts = [c.label for c in SUNG if "dartboard" in (getattr(c, "names", None) or ()) and not getattr(c, "text", None)]
        self.assertIn("misses", darts[0])
        bull = next(c for c in SUNG if "BULLSEYE" in c.label)
        self.assertGreaterEqual(bull.at, bar(song.PEAK))
        self.assertLess(bull.at, bar(song.PEAK + 2))

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes} - {None}) >= 4
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and "Riser" not in c.label and not getattr(c, "look", "").startswith("prog:")]
            self.assertFalse([c.label for c in lists if c.at < peak and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) or many(c) or "every colour" in c.label for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 4)


class Variety(unittest.TestCase):
    """The user's standing ask: every song its own, the A-Knot in many forms, the projector's own animations, a
    wide range of line looks, haze, and words that read."""

    def looks(self, prefix, cues=SUNG):
        return [c.look for c in cues if getattr(c, "look", "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        logos = self.looks("logo:")
        self.assertEqual(len(logos), len(set(logos)))
        self.assertGreaterEqual(len(set(logos)), 5)
        self.assertTrue(any("knot_partial" in c.label for c in SUNG))                               # drawing itself in
        for first in song.DROPS:                                                                     # in both drops
            self.assertTrue(any(bar(first) <= c.at <= bar(first + 23) for c in SUNG
                                if getattr(c, "look", "").startswith("logo:") or "knot" in (getattr(c, "names", None) or ())), first)

    def test_three_of_the_projectors_own_animations_are_big_moments(self):
        progs = self.looks("prog:animation")
        self.assertGreaterEqual(len(set(progs)), 3)
        for cue in (c for c in SUNG if getattr(c, "look", "").startswith("prog:")):
            nxt = min(c.at for c in SUNG if c.at > cue.at + 1e-6)
            self.assertGreaterEqual(nxt - cue.at, 2 * BAR - 0.01, cue.label)
            self.assertIn((round(cue.at, 3)), [round(a, 3) for a, _ in PROG_SPANS])

    def test_a_wide_range_of_line_looks_from_the_library(self):
        lines = {lk for p in ("geo:", "seq:", "haze:", "reel:") for lk in self.looks(p)}
        self.assertGreaterEqual(len(lines), 20)

    def test_the_breakdown_is_a_haze_section_with_no_picture(self):
        """Eight bars and more of beams in the haze: few points, long lines, no picture and no word."""
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        section = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(section), 10)
        for cue in section:
            self.assertFalse(getattr(cue, "names", None) or getattr(cue, "text", None), cue.label)
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "haze:")[:5] in ("haze:", "reel:"), cue.label)
                self.assertLessEqual(len(cue.points), 90, cue.label)

    def test_a_haze_sweep_in_a_drop_on_a_seeded_one_in_three(self):
        draws = {n: song.hazy(n) for n in song.DROPS}
        self.assertTrue(any(draws.values()))
        for n in song.DROPS:
            swept = [c for c in SUNG if "haze draw" in c.label and bar(n) <= c.at <= bar(n + 24)]
            self.assertEqual(bool(swept), draws[n], f"bar {n}")

    def test_every_line_kind_is_told_a_new_way_each_time(self):
        """A line that comes back never looks the same twice (with the page and without it)."""
        for cues in (SUNG, OURS):
            seen = {}
            for cue in cues:
                role = getattr(cue, "role", None)
                if role in song.KIND and cue.kind == show.FRAME:
                    key = (song.KIND[role], cue.label.split(":", 1)[-1], tuple(sorted(colours(cue))))
                    self.assertNotIn(key, seen, cue.label)
                    seen[key] = role

    def test_words_read_one_colour_and_never_spin(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and getattr(cue, "text", None):
                self.assertTrue(all(v < 128 for v in cue.cnf[6:9]), cue.label)
                self.assertNotIn("out of register", cue.label)
        self.assertEqual(len({p[2] for p in song.word("Mind", "gold", 120) if p[2]}), 1)


class Sung(unittest.TestCase):
    def test_the_lines_take_their_text_from_the_page(self):
        table, notes = song.slots(PAGE)
        self.assertEqual(TABLE["i.0"].text, line(0, 3))
        self.assertEqual(TABLE["a.0"].text, line(9, 3))
        self.assertEqual(TABLE["ay.1"].text, line(25, 4))
        self.assertEqual(TABLE["b.15"].text, line(41, 5))
        self.assertEqual(TABLE["by.0"].text, line(42, 3))
        self.assertEqual(len(table), 45)

    def test_the_real_page_fits_too_if_it_is_here(self):
        if song.LYRICS_FILE.is_file():
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(song.score().missed, [])

    def test_every_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: each line has a frame of its own that is whole within a beat of its
        onset (a pickup's picture on the bar line after it; the first line a beat early), and stays within it."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in song.LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names or c.text for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(onset - 1.0 * BEAT - 0.01 <= c.at <= onset + 0.26 * BEAT for c in mine), role)
                for cue in mine:
                    for when, k, how in getattr(cue, "lands", ()):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_lines_were_placed(self):
        """Pinned, so rework cannot drift them: (beats after the bar line, pictures) for some lines."""
        def lands(role, cues=SUNG):
            return [(round((c.at - song.BAR0) / BEAT % 4, 2), tuple(c.names)) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("i.0")[0], (0.0, ("thinking_head",)))
        self.assertEqual(lands("i.1")[0], (0.25, ("dartboard",)))
        self.assertEqual(lands("a.1")[0], (0.25, ("dartboard",)))
        self.assertEqual(lands("b.1")[0], (0.25, ("dartboard",)))
        self.assertEqual(lands("ay.0")[0], (1.5, ("heart",)))

    def test_words_come_from_the_page_and_our_own(self):
        own = {song.CREDIT_TITLE, *song.CREDITS}
        texts = {c.text for c in OURS if getattr(c, "text", None)}
        self.assertEqual(texts, own)
        sung = [c.text for c in SUNG if getattr(c, "text", None) and c.text not in own]
        self.assertGreaterEqual(len(sung), 7)
        words = {w.capitalize() for w in " ".join(NATO).split()}
        self.assertTrue(set(sung) <= words, sung)

    def test_blocked_words_are_refused(self):
        self.assertEqual(song.clean("party!"), "Party")
        song.BLOCKED.add(song._hash("party"))
        try:
            self.assertIsNone(song.clean("Party"))
            self.assertIsNone(song.key_word("any words then party"))
        finally:
            song.BLOCKED.discard(song._hash("party"))
        self.assertTrue(all(re.fullmatch(r"[0-9a-f]{8}", h) for h in song.BLOCKED))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:28.5", report)                 # drop 1's first line: the pickup at bar 15, beat 3.75
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(16, 4), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_the_artist_is_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.9 * BAR, cue.text)
                self.assertEqual(cue.cnf[6:11], [0] * 5, cue.text)          # no spin, flip or scroll: it reads
            title = [c for c in cues if getattr(c, "text", None) == song.CREDIT_TITLE][-1]
            self.assertGreater(title.at, credits[-1].at)
            self.assertGreaterEqual(cues[cues.index(title) + 1].at - title.at, 1.9 * BAR)
            self.assertGreaterEqual(sum(1 for p in title.points if p[2]), 50, title.label)


if __name__ == "__main__":
    unittest.main()
