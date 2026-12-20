"""The Run! show: it must fit the projector, stay on the song's grid, never sit still, put a picture on the wall
for every sung line as the word that names it starts, count on the counted syllables, and thank the artists. The lyric tests use neutral placeholder
text shaped like the pasted lyrics page (torn first header included): the song's words are not in this repo."""

import re
import unittest

from lightelf import art

from lightelf import show
from shows import lyrics, motion, run, songs

PAGE = """Verse]
Alpha bravo, charlie delta echo
Foxtrot golf, hotel india
Juliet kilo, lima mike
November oscar papa quebec
Alpha bravo, charlie delta echo
Foxtrot golf, hotel india
Juliet kilo, lima mike
November oscar, romeo sierra?

[Build]
Alpha bravo, charlie delta echo
Foxtrot golf, hotel india
Juliet kilo, lima mike
November oscar papa quebec
Alpha bravo, charlie delta echo
Foxtrot golf, hotel india
Juliet kilo, lima mike, tango
One, two, six (Go)
[Drop]
One, two, six, seven
Hey
Charlie delta echo
Hey
Charlie delta echo

[Bridge]
Uniform victor whiskey
Xray yankee zulu?
Tango uniform?
Victor whiskey xray yankee?
Zulu alpha bravo?
Alpha bravo charlie, delta echo foxtrot

[Build]
One, two, six (Go)
Lima mike
Papa quebec romeo

[Drop]
One, two, six, seven"""

OURS = run.cues(lyrics="")              # the show with no lyrics file
SUNG = run.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in run.slots(PAGE)[0]}
LINES = [f"verse {k}" for k in range(8)] + [f"build {k}" for k in range(7)] + [f"bridge {k}" for k in range(6)] + ["calm 0", "calm 1"]


def arrival(cue: show.Cue, k: int) -> float:
    """When point k of a frame is out (a frame is drawn as it arrives)."""
    return cue.at - (len(cue.points) - 1 - k) / motion.WIRE


def first_lit(cue: show.Cue, after: int = 0) -> int:
    return next(i for i in range(after, len(cue.points)) if cue.points[i][2])


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 110)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, run.DURATION)

    def test_the_songs_are_found_by_name(self):
        self.assertIs(songs.load("run"), run)
        self.assertEqual(songs.load("delilah").TITLE.split()[0], "Delilah")


class Grid(unittest.TestCase):
    def test_the_grid_is_the_songs(self):
        self.assertAlmostEqual(run.bar(0), 0.296, places=3)
        self.assertAlmostEqual(run.bar(24), 42.963, places=2)        # drop 1
        self.assertAlmostEqual(run.bar(76), 135.407, places=2)       # the last drop
        self.assertIn("THE drop", run.where(run.bar(76) + 0.1))

    def test_beams_land_on_the_beat(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                halves = (cue.at - run.BAR0) / (run.BEAT / 2)
                self.assertAlmostEqual(halves, round(halves), places=3, msg=cue.label)


class Moves(unittest.TestCase):
    def test_nothing_holds_longer_than_two_bars(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, 2 * run.BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((24, 30), (40, 47), (76, 82), (84, 87), (92, 99)):
            ats = [c.at for c in SUNG if run.bar(first) - 0.01 <= c.at <= run.bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * run.BAR + 0.01, f"bar {first}-{last} at {a:.1f}s")


class Paced(unittest.TestCase):
    def test_blanked_points_are_time(self):
        a, b = [[0, 0, 0, 0], [10, 0, 7, 0]], [[50, 50, 0, 0], [60, 50, 7, 0], [70, 50, 7, 0]]
        points, at = motion.paced([(10.0, a), (10.4, b)], dark=0.2)
        lead = round(0.2 * motion.WIRE)
        self.assertTrue(all(p[2] == 0 for p in points[:lead + 1]))           # dark first
        self.assertEqual(points.index(b[1]) - 1, lead + round(0.4 * motion.WIRE))   # b starts 0.4 s after a
        self.assertAlmostEqual(at, 10.4 + len(b) / motion.WIRE, places=6)
        self.assertEqual(sum(1 for p in points if p[2]), 3)                  # nothing extra is lit

    def test_a_frame_cannot_hold_more_than_its_points(self):
        with self.assertRaises(ValueError):
            motion.paced([(0.0, [[0, 0, 0, 0]]), (2.0, [[0, 0, 0, 0]])])


class Drops(unittest.TestCase):
    def test_the_turns_switch_out_of_black_on_the_recorded_attacks(self):
        for cues in (SUNG, OURS):
            for n in run.DROPS:
                target = run.bar(n, 0 if n == 40 else -.5)
                i = next(i for i, c in enumerate(cues) if abs(c.at - target) < 1e-6)
                drop, dark = cues[i], cues[i - 1]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertTrue(show.is_program(drop))
                self.assertAlmostEqual(drop.at - dark.at, run.TURN_DARK)
                self.assertGreaterEqual(len(drop.scenes), 8)
                self.assertNotEqual(drop.scenes[1].group, "dots")
                if n == 40:
                    # Step eight answers the delayed bass at +650 ms.
                    self.assertEqual(drop.scenes[7].group, "dots")
                    self.assertEqual(drop.scenes[8].picture, motion.STAR12)
                    self.assertAlmostEqual(sum(x.seconds for x in drop.scenes[1:8]), .7)

    def test_the_drops_the_count_runs_into_are_dark_first_and_whole_on_the_downbeat(self):
        for n in run.SLAMS:
            drop = next(c for c in SUNG if c.kind == show.FRAME and abs(c.at - run.bar(n)) < 0.02)
            dark = first_lit(drop) - 1
            self.assertGreaterEqual(dark / motion.WIRE, 0.08, f"bar {n}")
            self.assertEqual(len(drop.points) - dark, 30)
            first, second = drop.points[dark + 1], drop.points[dark + 3]
            # Cross almost at right angles, instead of tracing a narrow wedge.
            self.assertLess(abs(first[0] * second[0] + first[1] * second[1]), .15 * motion.E ** 2)
            crossed = drop.send_start + drop.seconds * (dark + 4) / len(drop.points)
            self.assertAlmostEqual(crossed, run.bar(n, -.5), delta=.025)

    def test_the_rainbow_waits_for_the_last_drop(self):
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        lists = [c for c in SUNG if show.is_program(c)]
        self.assertFalse(any(flowing(c) for c in lists if c.at < run.bar(76)))
        self.assertGreater(sum(flowing(c) for c in lists if c.at >= run.bar(76)), 12)

    def test_the_risers_tighten(self):
        scenes = run.G.riser(lambda i: motion.spec(motion.STAR8), 8, 0.3, 0.1)
        played = scenes[1:] + scenes[:1]
        self.assertGreater(played[0].seconds, played[-2].seconds)


def counted(n: int) -> list:
    """The count into bar n + 1: its frames, in order (texts '1', '2', ... or '3 <shout>')."""
    return [c for c in SUNG if c.kind == show.FRAME and run.bar(n - 1) < c.at < run.bar(n + 1)
            and (getattr(c, "text", None) or "")[:1].isdigit()]


class Count(unittest.TestCase):
    def test_each_number_is_its_own_frame_on_its_syllable(self):
        """One frame per number (a frame paced with blanked points showed its numbers late or not at all on
        the real laser): each whole on its counted syllable or up to 0.15 s before it (0.2 s on a hand), never after."""
        for n, beats in ((23, run.COUNT), (71, run.COUNT), (31, run.COUNT4), (83, run.COUNT4)):
            frames = counted(n)
            self.assertEqual([c.text.split()[0] for c in frames], [str(i + 1) for i in range(len(beats))], f"bar {n}")
            for i, (cue, beat) in enumerate(zip(frames, beats)):
                early = run.bar(n, beat) - cue.at
                if len(beats) == 3 and i == 2:                  # the 3 shares its frame with the shout
                    self.assertTrue(run.bar(n, beat) < cue.at < run.bar(n, run.SHOUT_AT[n]), f"bar {n}: 3")
                else:
                    # a hand is heavier to send than a digit, so a count on a hand starts up to 0.2 s ahead (never late)
                    limit = 0.2 if "on a hand" in cue.label else 0.15
                    self.assertTrue(-0.005 <= early <= limit, f"bar {n}: {i + 1} lands {early:+.2f} s early")

    def test_the_heart_comes_up_with_the_first_count(self):
        one = counted(23)[0]
        self.assertTrue(any(p[2] == art.COLORS["red"] for p in one.points))     # the red heart rides with the 1
        self.assertFalse(any(p[2] == art.COLORS["red"] for p in counted(23)[1].points))
        # it rides with the 1 (no room for a frame of its own), so it can be a little after its own word
        self.assertAlmostEqual(one.at, run.bar(22, 3.0), delta=0.15)

    def test_the_page_says_how_far_to_count(self):
        short = PAGE.replace("One, two, six (Go)", "One, two (Go)")
        cues = run.cues(lyrics=short)
        self.assertEqual(len([c for c in cues if getattr(c, "text", "") == "1"]), 4)

    def test_the_title_word_is_whole_just_before_it_is_shouted(self):
        """It shares a frame with the 3, ~0.36 s before it: that frame lands halfway between them."""
        for n, beat in run.SHOUT_AT.items():
            cue = next(c for c in SUNG if c.kind == show.FRAME and run.bar(n) < c.at < run.bar(n + 1)
                       and (getattr(c, "text", None) or "").endswith("!"))
            early = run.bar(n, beat) - cue.at
            self.assertTrue(0 <= early <= 0.2, f"bar {n}: whole {early:.2f} s before the shout")


class Sung(unittest.TestCase):
    def test_the_torn_first_header_still_names_a_section(self):
        sections, _ = lyrics.parse_lyrics(PAGE, tags={})
        self.assertEqual([tag for tag, _ in sections], ["verse", "build", "drop", "bridge", "build", "drop"])
        self.assertEqual(sections[1][1][-1].asides, ["Go"])

    def test_every_line_of_the_page_has_a_phrase(self):
        _, notes = run.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(TABLE["verse 7"].text, "November oscar, romeo sierra?")
        self.assertEqual(TABLE["bridge 2"].text, "Tango uniform?")
        self.assertEqual(TABLE["calm 1"].text, "Papa quebec romeo")
        self.assertEqual(TABLE["shout 0"].text, "Go")

    def test_every_sung_line_gets_pictures_and_each_lands_on_its_word(self):
        """Verse, build, bridge and the calm lines, with the lyrics page and without it: every line has at least
        one picture; each part of each of its frames is out within a tenth of a second of the measured onset of
        its word (whole as the word starts; a part that is written in starts then); nothing is ahead of the line."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in run.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(any(c.names for c in mine), role)
                onset = run.bar(slot.bar)
                for cue in mine:
                    for when, k, how in cue.lands:
                        self.assertLessEqual(abs(arrival(cue, k) - when), 0.1, f"{role}: {arrival(cue, k) - when:+.2f} s from its word")
                        self.assertGreaterEqual(when, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 0.6) * run.BEAT, f"{role}: whole {cue.at - onset:.2f} s after the onset")

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: beats after the line's onset (verse) or bar and beat (the rest)."""
        lands = lambda role: [(round((when - run.bar(TABLE[role].bar)) / run.BEAT, 2), name)
                              for c in SUNG if getattr(c, "role", None) == role for (when, _, _), name in zip(c.lands, c.names)]
        self.assertEqual(lands("verse 0"), [(0.0, "eye"), (2.5, "eyes")])
        self.assertEqual(lands("verse 2"), [(0.0, "hand"), (2.5, "flag")])                    # the racing flag, on the last word
        self.assertEqual(lands("verse 4"), [(0.0, "eye"), (2.5, "double vision")])            # blurred, then seen double
        self.assertEqual(lands("verse 7"), [(0.0, "heart"), (2.0, "broken heart"), (2.75, "skull")])
        self.assertEqual(lands("build 6"), [(0.5, "hands"), (2.5, "flag")])
        at = lambda role: [round((when - run.BAR0) / run.BEAT, 2) for c in SUNG if getattr(c, "role", None) == role for when, _, _ in c.lands]
        self.assertEqual(at("bridge 0"), [57 * 4 + 1.0, 57 * 4 + 2.0, 57 * 4 + 2.5, 57 * 4 + 3.0])     # the room, then a wall a syllable
        self.assertEqual(at("bridge 5"), [62 * 4 + 1.75, 62 * 4 + 3.0])
        self.assertEqual(at("calm 0")[0], 73 * 4 + 0.5)
        self.assertEqual(at("calm 1"), [74 * 4 + 2.95])

    def test_the_heart_breaks_only_when_the_line_ends_on_its_question(self):
        names = lambda role: [n for c in SUNG if getattr(c, "role", None) == role for n in c.names]
        self.assertIn("skull", names("verse 7"))
        for role in ("verse 3", "build 3"):
            self.assertEqual(set(names(role)), {"heart", "ecg"}, role)

    def test_seeing_double_is_two_copies_in_two_colours(self):
        cue = next(c for c in SUNG if getattr(c, "role", None) == "verse 4" and c.text)
        self.assertEqual(cue.text.lower(), TABLE["verse 4"].text.split()[-1].lower())       # the line's last word, and only that
        word = [p for p in cue.points[cue.lands[0][1] + 1:] if p[2]]
        self.assertEqual({p[2] for p in word}, {motion.C["green"], motion.C["red"]})
        self.assertLessEqual(len(cue.points), 160)

    def test_the_short_lines_of_the_drop_are_whole_as_they_are_sung(self):
        for role, late in (("shout-line 0", 0.5), ("shout-line 1", 0)):
            slot = TABLE[role]
            cue = next(c for c in SUNG if (getattr(c, "text", None) or "").lower() == slot.text.lower()
                       and abs(c.at - run.bar(slot.bar)) < 0.4)
            self.assertAlmostEqual(cue.at, run.bar(slot.bar, late), places=3, msg=role)
        for role, shown in (("short 0", TABLE["short 0"].text.split()[-1]), ("short 1", TABLE["short 1"].text)):
            cue = next(c for c in SUNG if getattr(c, "role", None) == role)           # seen double, then printed twice
            self.assertEqual(cue.text.lower(), shown.lower())
            self.assertAlmostEqual(cue.at, run.bar(TABLE[role].bar), places=3, msg=role)

    def test_a_line_that_comes_round_again_gets_other_pictures(self):
        for i in range(4):
            passes = [f"verse {i}", f"verse {i + 4}", f"build {i}"] + ([f"build {i + 4}"] if i < 3 else [])
            looks = [tuple((c.names, tuple(c.cnf), tuple(sorted({p[2] for p in c.points if p[2]})))
                           for c in SUNG if getattr(c, "role", None) == role) for role in passes]
            self.assertEqual(len(set(looks)), len(passes), f"line {i + 1}")
            if i < 3:                                                    # hotter each time (the heart stays red)
                self.assertEqual(len({look[0][2] for look in looks}), len(passes), f"line {i + 1}: colours")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())
                 and not c.text[:1].isdigit()]                                   # the count's numbers are not words
        self.assertGreaterEqual(len(pictures), 50)
        self.assertGreater(len(pictures), 2.5 * len(words))
        for first, last in ((8, 23), (24, 56), (56, 64), (72, 76), (76, 100), (100, 108)):       # and in every part of the song
            self.assertTrue(any(run.bar(first) - 1 <= c.at < run.bar(last) for c in pictures), f"bars {first}-{last}")

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in ("alpha", "foxtrot", "juliet", "november", "uniform", "xray", "tango", "lima mike", "papa", "hey", "charlie", "'go", "zulu"):
                self.assertNotIn(private, cue.label.lower())

    def test_the_report_places_every_phrase_without_its_words(self):
        report = run.slot_report(PAGE, words=False)
        self.assertIn("0:14.1", report)                 # verse line 1: bar 7, beat 3
        self.assertNotIn("Alpha", report)
        self.assertIn("Alpha", run.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(run.OWN_WORDS)
        for text in run.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreater(len(texts), 12)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_before_the_final_blackout_and_can_be_read(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in run.CREDITS]
            self.assertEqual([c.text for c in credits], [run.CREDITS[0], run.CREDITS[0], run.CREDITS[1]])
            self.assertTrue(all(run.bar(100) < c.at < cues[-1].at for c in credits))
            after = cues[cues.index(credits[-1]) + 1]
            self.assertGreaterEqual(credits[2].send_start - credits[0].at, 1.4 * run.BAR)     # MPH, whole
            self.assertGreaterEqual(after.send_start - credits[2].at, 1.2 * run.BAR)          # the featured artists, whole
            self.assertEqual(after.text, run.SHOUT)                                           # then the title

    def test_fonts_and_colours_keep_changing(self):
        labels = " ".join(c.label for c in SUNG if getattr(c, "text", None))
        fonts = {f for f in motion.FONTS if f in labels}
        self.assertGreaterEqual(len(fonts), 4)
        colours = {tuple(sorted({p[2] for p in c.points if p[2]})) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(colours), 10)


if __name__ == "__main__":
    unittest.main()
