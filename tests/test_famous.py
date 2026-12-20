"""The Famous show (shows/tracks/famous.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a
frame, no size pulse on a frame that is gone within a bar and a half), give every sung or rapped line a picture
on its words, hit the title word six ways, keep the rainbow for the third turn of the loop, keep words it should
not show off the wall, and thank the artist. The lyric tests use neutral placeholder text shaped like the pasted
lyrics page (no section headers; asides in brackets): the song's words are not in this repo."""

import hashlib
import re
import unittest

from lightelf import art, show
from shows.tracks import famous
from shows import lyrics, motion

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, aside: bool = False, words: int = 4) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair (so a test can tell them apart)."""
    text = " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()
    return text + (" (Hup)" if aside else "")


def page() -> str:
    """A page shaped like the real one: 7 intro lines, 12 of verse 1, 5 of the hook, 12 of verse 2, 1 of the break,
    4 x 7 of the loop, 5 of the outro, with the asides on the same lines."""
    asides = ({5} | {7 + i for i in (2, 6, 7, 10)} | {19 + i for i in (3, 4)} | {24 + i for i in (4, 5, 8, 9, 10, 11)} | {36} |
              {37 + i for i in (3, 6, 8, 10, 13, 15, 17, 18, 19, 20, 22)})
    return "\n".join(["# a pasted page", ""] + [line(n, n in asides) for n in range(70)])


PAGE = page()
OURS = famous.cues(lyrics="")              # the show with no lyrics file
SUNG = famous.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in famous.slots(PAGE)[0]}
LINES = ([f"intro {k}" for k in range(6)] + [f"verse {k}" for k in range(12)] + [f"hook {k}" for k in range(5)] +
         [f"rap {k}" for k in range(4)] + [f"chant {k}" for k in range(8)] + ["break"] + [f"outro {k}" for k in range(5)])
bar, BAR, BEAT = famous.bar, famous.BAR, famous.BEAT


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
        self.assertEqual(famous.score(PAGE).missed, [])
        self.assertEqual(famous.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, famous.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(famous, name), name)
        self.assertEqual((famous.TITLE, famous.ARTIST), ("Famous", "Kanye West"))


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """87 BPM, not the 174 the playlist analysis read; the bass comes in on these bar lines."""
        self.assertAlmostEqual(famous.BPM, 87.0)
        self.assertAlmostEqual(bar(0), 0.028, places=3)
        self.assertAlmostEqual(bar(6), 16.58, places=2)          # the drums come in
        self.assertAlmostEqual(bar(28), 77.27, places=2)         # verse 2
        self.assertAlmostEqual(bar(40), 110.37, places=2)        # the beat switch
        self.assertIn("beat switch", famous.where(bar(40) + 0.1))
        self.assertIn("RAINBOW", famous.where(bar(52) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - famous.BAR0) / (BEAT / 10)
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

    def test_the_parts_with_drums_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((6, 10), (14, 21), (28, 39), (40, 58)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")


class Drops(unittest.TestCase):
    def test_the_kick_opens_a_whole_graphic_after_darkness(self):
        for cues in (SUNG, OURS):
            shapes = set()
            for n, kick in zip(famous.DROPS, (38.649, 77.269, 110.373, 126.925, 143.476), strict=True):
                i = next(i for i, c in enumerate(cues) if abs(c.at - kick) < .005)
                dark, drop, picture = cues[i - 1:i + 2]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertTrue(show.is_program(drop))
                self.assertEqual(len(drop.commands), 2)
                self.assertAlmostEqual(drop.at - dark.at, famous.SHORT_BLACKOUT if n == 46 else 1.14)
                # Only two beats separate the comic burst and the return of the loop.
                self.assertGreaterEqual(min(dark.slack, drop.slack), .079 if n == 46 else .1)
                self.assertGreaterEqual(picture.send_start - drop.at, .4)
                first = drop.scenes[1] if len(drop.scenes) > 1 else drop.scenes[0]
                self.assertNotEqual(first.group, "dots")
                self.assertFalse(any(first.channels.get(k) for k in ("draw", "zoom", "size")))
                shapes.add((first.group, first.picture))
            self.assertEqual(len(shapes), len(famous.DROPS))

    def test_the_kicks_leave_the_vocal_answers_in_place(self):
        self.assertEqual(at(SUNG, 14, 1.2)[0].names, ("crown",))
        self.assertEqual(at(SUNG, 28, 2)[0].names, ("balloons",))
        self.assertEqual(at(SUNG, 45, 2)[0].role, "hype 1")
        self.assertEqual(at(SUNG, 52, 2)[0].role, "loop 2.0")
        word = at(SUNG, 40, 1.1)[0]
        self.assertEqual(word.role, "loop 0.0")
        self.assertEqual(word.text, famous.key_word(TABLE["loop 0.0"].text, 0))
        self.assertGreaterEqual(word.send_start, bar(40, .1))
        self.assertLessEqual(word.at, bar(40, .1) + BEAT + 1e-6)
        self.assertGreaterEqual(SUNG[SUNG.index(word) + 1].send_start - word.at, .45)

    def test_the_beat_comes_in_out_of_a_frame_that_is_dark_first(self):
        for n in famous.SLAMS:
            drop = next(c for c in SUNG if c.kind == show.FRAME and abs(c.at - bar(n)) < 0.02)
            dark = next(i for i, p in enumerate(drop.points) if p[2]) - 1
            self.assertGreaterEqual(dark / motion.WIRE, 0.08, f"bar {n}")

    def test_the_rainbow_waits_for_the_third_turn_of_the_loop(self):
        peak = bar(famous.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 9)

    def test_the_first_turns_of_the_loop_are_red_gold_and_green_then_white(self):
        C = art.COLORS
        hit = at(SUNG, 40, 1.1)[0]
        self.assertEqual(colours(hit), {C["red"], C["yellow"], C["green"]})
        self.assertIn(C["white"], colours(at(SUNG, 46, 1.1)[0]))


class Sung(unittest.TestCase):
    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = famous.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len([s for s in table if s.kind == "line"]), 70)
        self.assertEqual(TABLE["intro 0"].text, line(0))
        self.assertEqual(TABLE["verse 0"].text, line(7))
        self.assertEqual(TABLE["hook 3"].text, line(22))
        self.assertEqual(TABLE["chant 7"].text, line(35))
        self.assertEqual(TABLE["loop 0.0"].text, line(37))
        self.assertEqual(TABLE["outro 4"].text, line(69))
        self.assertTrue(all(s.text == "Hup" for s in table if s.kind == "adlib"))

    def test_the_real_page_fits_too_if_it_is_here(self):
        if famous.LYRICS_FILE.is_file():
            self.assertEqual(famous.slots()[1], [])

    def test_every_sung_or_rapped_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own that is whole between the
        line's measured onset and its end (plus a little), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in famous.slots("")[0]})):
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
        """Pinned, so rework cannot drift them: (beats after the bar line, picture) for some lines."""
        def lands(role, cues=SUNG):
            return [(round((c.at - famous.BAR0) / BEAT % 4, 2), c.names) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("intro 2"), [(0.3, ("broken heart",)), (2.8, ("birds",))])
        self.assertEqual(lands("verse 1"), [(0.3, ("camera",)), (2.2, ("camera flash",))])
        self.assertEqual(lands("verse 7"), [(1.0, ("strangers",))])
        self.assertEqual(lands("hook 1"), [(1.6, ("heart",)), (2.6, ("heart beat",)), (0.5, ("people",))])
        self.assertEqual(lands("rap 1"), [(0.5, ("car",)), (2.0, ("car", "wave"))])
        self.assertEqual(lands("chant 2"), [(0.3, ("jet",))])
        self.assertEqual([c.names for c in SUNG if getattr(c, "role", None) == "hype 0"], [("lighters",)] * 3)
        self.assertEqual([round((c.at - bar(48)) / BEAT, 2) for c in SUNG if getattr(c, "names", None) == ("dancer",)], [0.0, 1.0, 2.0, 3.0])

    def test_every_whoop_of_the_chant_gets_its_flash_on_beat_two(self):
        for k, n in enumerate((32, 33, 35, 36, 37, 38)):
            cue = next(c for c in SUNG if getattr(c, "role", None) == f"whoop {k}")
            self.assertAlmostEqual(cue.at, bar(n, 1.0), places=3)
            self.assertLessEqual(len(cue.points), 34)

    def test_the_title_word_hits_six_times_and_never_the_same_way(self):
        hits = [at(SUNG, n, beat)[0] for n, beat in ((12, 1.0), (13, 1.1), (16, 1.0), (17, 1.0), (20, 1.0), (21, 1.1))]
        self.assertEqual([c.text for c in hits], [famous.WORD, famous.WORD, None, None, famous.WORD, famous.WORD])
        self.assertEqual([c.names for c in hits][2:4], [("struck-out star",), ("strangers",)])
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in hits}
        self.assertEqual(len(looks), 6)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """The show picks which word of which line to show; a blocked one is replaced by the line's picture."""
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        target = famous.key_word(TABLE["hook 3"].text)
        self.assertIn(target, shown)
        blocked = set(famous.BLOCKED)
        famous.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(famous.clean(target))
            cues = famous.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any(c.names == ("birds",) for c in cues if getattr(c, "role", None) == "hook 3"))
        finally:
            famous.BLOCKED.clear()
            famous.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up_and_never_from_the_first_verse(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in famous.OWN_WORDS + famous.CREDITS]
        self.assertGreaterEqual(len(mine), 12)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")
            self.assertFalse(cue.role.startswith("verse"), cue.label)

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 90)
        self.assertGreater(len(pictures), 5 * len(words))
        for first, last in ((0, 6), (6, 10), (10, 22), (22, 28), (28, 40), (40, 58), (58, 64), (64, 71)):
            self.assertTrue(any(bar(first) <= c.at < bar(last) for c in pictures), f"bars {first}-{last}")

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = famous.slot_report(PAGE, words=False)
        self.assertIn("1:18.0", report)                 # the first line of verse 2 starts on beat 2 of bar 28
        self.assertIn("1:50.4", report)                 # the loop's first line, just after the downbeat of bar 40
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), famous.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(famous.OWN_WORDS)
        for text in famous.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 8)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_before_the_final_blackout_and_can_be_read(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in famous.CREDITS]
            self.assertEqual([c.text for c in credits], list(famous.CREDITS))
            self.assertTrue(all(bar(58) < c.at < cues[-1].at for c in credits))
            for cue, bars in zip(credits, (1.4, 1.2)):
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, bars * BAR, cue.text)
            title = cues[-2]
            self.assertEqual(title.text, famous.WORD)                                    # then the title, last of all
            self.assertGreaterEqual(cues[-1].at - title.at, 1.4 * BAR)

    def test_fonts_and_colours_keep_changing(self):
        labels = " ".join(c.label for c in SUNG if getattr(c, "text", None))
        self.assertGreaterEqual(len({f for f in motion.FONTS if f in labels}), 3)
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
