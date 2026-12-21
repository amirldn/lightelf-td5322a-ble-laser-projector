"""The show for 'it was never a waste' (shows/tracks/it_was_never_a_waste.py): it must fit the projector, stay on the
song's measured grid, never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing
timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give every sung line a
picture on its words (the few scored otherwise are named, with the reason), bring the torch back hotter on every
big drop, keep the rainbow for the peak, keep blocked words off the wall and beams out of the letters, give eight
bars to the haze, and thank the artist. The lyric tests use neutral placeholder text shaped like the pasted lyrics
page (no section headers, forty-four short lines): the song's words are not in this repo."""

import hashlib
import random
import unittest
from pathlib import Path
from unittest.mock import patch

from lightelf import art, show
from shows import icons, motion
from shows.tracks import it_was_never_a_waste as song

SHORT = "vil lix tiz fiz lat tav tix vat yit jil zet jat".split()       # placeholder words, short and cheap to draw


def line(n: int, words: int = 7) -> str:
    """Placeholder line n: `words` short words, each line its own."""
    return " ".join(SHORT[(n * 5 + i * 7) % len(SHORT)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(44)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
ROLES = [s.role for s in song.slots(PAGE)[0]]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = ((0, 0), (16, 4.5), (56, 3.5), (88, 3.25), (104, 3.5))     # the torch, hotter each time, to the peak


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


def builtin(cue) -> bool:
    return (getattr(cue, "look", None) or "").startswith("prog:")


def role(cue) -> str:
    return getattr(cue, "role", None) or "-"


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

    def test_every_send_has_a_tenth_of_a_second_to_spare(self):
        for cues in (OURS, SUNG):
            for cue in cues[1:]:
                self.assertGreaterEqual(cue.slack, 0.1 - 1e-6, cue.label)

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(song.score(PAGE).missed, [])
        self.assertEqual(song.score("").missed, [])

    def test_it_ends_dark_as_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(SUNG[-1].at, bar(song.END), places=3)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("it was never a waste", "MAPLO"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)

    def test_the_pictures_it_borrows_are_there(self):
        song._kit()
        for name in song.BORROWED:
            self.assertIn(name, icons.ICONS, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """136 BPM from 0.017 s; the drops come in on these bar lines; the song has stopped by bar 128."""
        self.assertAlmostEqual(song.BPM, 136.0, places=2)
        self.assertAlmostEqual(bar(0), 0.017, places=3)
        self.assertAlmostEqual(bar(16), 28.25, places=2)          # drop 1
        self.assertAlmostEqual(bar(56), 98.84, places=2)          # drop 2
        self.assertAlmostEqual(bar(80), 141.19, places=2)         # drop 3
        self.assertAlmostEqual(bar(88), 155.31, places=2)         # drop 4
        self.assertAlmostEqual(bar(104), 183.545, places=2)        # the peak
        self.assertAlmostEqual(bar(song.END), 225.90, places=1)
        self.assertIn("RAINBOW", song.where(bar(104) + 0.1))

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
    def test_the_wall_is_never_dark_for_long_except_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:-1]):
                if a.kind == show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)

    def test_nothing_holds_longer_than_two_bars_but_the_projectors_own_animations(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, (3 if builtin(a) else 2) * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                own = all(sc.group.startswith("animation") for sc in cue.scenes)   # the projector's own animations play by themselves
                self.assertTrue(own or motion.moves(cue.scenes), cue.label)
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
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_half(self):
        for first, last in song.LIVELY:
            mine = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(mine, mine[1:]):
                if not builtin(a):
                    self.assertLessEqual(b.at - a.at, 1.6 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")

    def test_beams_and_line_figures_play_through_the_song(self):
        lists = [c for c in SUNG if show.is_program(c) and not builtin(c)]
        figures = [c for c in SUNG if str(getattr(c, "look", "")).startswith(("haze:", "geo:", "reel:"))
                   and not show.is_program(c)]
        self.assertGreaterEqual(len(lists), 25)
        self.assertGreaterEqual(len(lists) + len(figures), 45)


class Drops(unittest.TestCase):
    def test_every_drop_opens_with_a_program_on_the_downbeat(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                cue = next(c for c in cues if abs(c.at - bar(n)) < 1e-6)
                i = cues.index(cue)
                self.assertTrue(show.is_program(cue))
                self.assertEqual(cues[i - 1].kind, show.BLACKOUT)
                self.assertAlmostEqual(cue.at - cues[i - 1].at, 1.0)
                self.assertGreaterEqual(cues[i + 1].send_start - cue.at, 0.35)

    def test_a_riser_runs_into_every_drop(self):
        for n in song.DROPS:
            before = [c for c in SUNG if bar(n - 2) <= c.at < bar(n) and show.is_program(c)]
            self.assertTrue(any(c.label.startswith("Riser") for c in before), n)

    def test_the_torch_comes_back_hotter_each_time_to_the_peak(self):
        hits = [at(SUNG, n, beat)[0] for n, beat in MOTIF]
        for cue in hits:
            self.assertIn("torch", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1])), 6)                     # the whole rainbow, at last
        self.assertLess(max(len(colours(c)) for c in hits[:-1]), 4)
        self.assertEqual(len({tuple(sorted(colours(c))) for c in hits}), len(MOTIF))
        self.assertLess(len(hits[0].points), len(hits[1].points))        # far off, then in beams
        self.assertIn("knot", hits[2].names)                             # the A-Knot beside it on drop 2
        self.assertIn("mountain_climber", hits[3].names)                 # carried to the summit on drop 4

    def test_the_end_answers_the_intro_the_child_holds_the_torch(self):
        for cues in (SUNG, OURS):
            end = next(c for c in cues if "END OF THE STORY" in c.label)
            self.assertEqual(end.names, ("parent_and_child",))
            self.assertGreaterEqual(len(colours(end)), 6)
            self.assertGreater(end.at, bar(song.PEAK))

    def test_the_rainbow_waits_for_the_peak(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and not builtin(c)]
            self.assertFalse([c.label for c in lists if c.at < peak and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) or many(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 5)


class Literal(unittest.TestCase):
    """Where a line names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_lines_get_what_they_name(self):
        want = {"a0": "eye", "a1": "sun", "a2": "crossroads", "a3": "road", "a4": "scales", "a5": "heart",
                "b1": "hourglass", "b2": "parent_and_child", "b3": "mountain_climber", "b4": "storm_cloud",
                "b5": "sprout", "c0": "praying", "c1": "candle", "c2": "skeleton", "c3": "envelope", "c4": "sun",
                "c5": "torch", "c6": "dancer", "c7": "lightbulb", "x0": "eyes", "x5": "heart", "y3": "mountain_climber",
                "y4": "storm_cloud", "z1": "bonfire", "z2": "skeleton", "z7": "lightbulb"}
        for cues in (SUNG, OURS):
            for r, name in want.items():
                cue = next(c for c in cues if role(c) == r and c.kind == show.FRAME)
                self.assertIn(name, cue.names, cue.label)

    def test_the_projectors_own_animations_score_the_story(self):
        looks = {c.look: c for c in SUNG if builtin(c)}
        self.assertEqual(set(looks), {"prog:animation_a:6", "prog:animation_a:26", "prog:animation_b:2"})
        self.assertAlmostEqual(looks["prog:animation_a:26"].at, bar(91, 2.2), places=3)     # a purpose
        self.assertAlmostEqual(looks["prog:animation_b:2"].at, bar(107, 2.2), places=3)     # dancing


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len(set(knots)))
        drawn_in = [c for c in SUNG if "knot" in getattr(c, "names", ())]       # and drawn into the song's own pictures
        self.assertGreaterEqual(len(drawn_in), 2)

    def test_the_line_looks_are_many(self):
        self.assertGreaterEqual(len(set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:") + self.looks("reel:"))), 20)

    def test_eight_bars_go_to_the_haze_with_no_picture(self):
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        for cues in (SUNG, OURS):
            mine = [c for c in cues if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
            self.assertGreaterEqual(len(mine), 8)
            for c in mine:
                self.assertFalse(getattr(c, "names", ()), c.label)
                self.assertFalse(getattr(c, "text", None), c.label)
                if c.kind == show.FRAME:
                    self.assertLessEqual(len(c.points), 60, c.label)                    # few points, long lines

    def test_a_drop_gets_a_haze_sweep_one_time_in_three_by_a_seeded_roll(self):
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROPS if random.Random(f"it-was-never-a-waste:{n}").random() < 1 / 3))
        rolls = [n for slug in "abcdefghij" for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 50)                                         # sometimes, not always
        sweeps = [c for c in SUNG if c.label.startswith("A haze sweep")]
        self.assertEqual(len(sweeps), len(song.HAZE_DROPS))


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_out_by_its_place(self):
        table, notes = song.slots(PAGE)
        for letter, phrases in song.PHRASES.items():
            for k, (*_, index) in enumerate(phrases):
                self.assertEqual(TABLE[f"{letter}{k}"].text, line(index))
        self.assertEqual(notes, [])
        short, notes = song.slots("\n".join(line(n) for n in range(8)))
        self.assertTrue(notes)                                   # a short page: the missing lines are pictures only

    def test_default_captions_are_sparse_and_bar_pinned(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "it-was-never-a-waste-captions.txt")
        target = TABLE["c0"]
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
        """With the lyrics page and without it: every line not scored otherwise (COVERED) has a cue on its measured
        onset. Two drop lines open with beams and answer with their own drawing."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for r in ROLES:
                slot, mine = table[r], [c for c in cues if role(c) == r]
                if r in song.COVERED:
                    self.assertFalse(mine, r)
                    continue
                self.assertTrue(mine, r)
                self.assertTrue(all(c.names for c in mine), r)
                self.assertTrue(any(abs(c.at - bar(slot.bar)) < 0.01 for c in mine), r)
                if r in ("x5", "y3"):
                    self.assertTrue(show.is_program(mine[0]))
                    self.assertEqual(mine[1].kind, show.FRAME)
                    self.assertLess(mine[1].at - mine[0].at, BAR)
                for cue in mine:
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", r)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=r)

    def test_what_scores_the_lines_without_a_frame_is_there(self):
        self.assertEqual(set(song.COVERED), {"y5", "z4", "z6"})
        looks = {c.look for c in SUNG if getattr(c, "look", None)}
        self.assertIn("prog:animation_a:26", looks)              # y5
        self.assertIn("prog:animation_b:2", looks)               # z6
        self.assertTrue(any(show.is_program(c) and abs(c.at - bar(104)) < 1e-6 for c in SUNG))                           # z4: the peak's hit

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the picture of some lines."""
        def first(r):
            c = next(c for c in SUNG if role(c) == r)
            b = (c.at - song.BAR0) / BAR
            return int(b), round(b % 1 * 4, 2)
        self.assertEqual(first("a0"), (0, 2.0))
        self.assertEqual(first("a6"), (9, 3.0))
        self.assertEqual(first("b3"), (21, 2.75))
        self.assertEqual(first("c0"), (40, 2.0))
        self.assertEqual(first("c4"), (48, 1.0))
        self.assertEqual(first("x0"), (72, 2.0))
        self.assertEqual(first("y3"), (88, 0.0))
        self.assertEqual(first("z0"), (96, 2.0))
        self.assertEqual(first("z5"), (106, 0.25))

    def test_the_line_that_comes_back_never_looks_the_same_twice(self):
        words = [c for c in SUNG if role(c) in song.WAY]
        self.assertEqual(len(words), len(song.WAY_LOOKS))
        self.assertTrue(all(c.text for c in words))
        self.assertEqual(len({c.label.rsplit(") ", 1)[-1] for c in words}), len(words))
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c))), tuple(c.names)) for c in words}), len(words))

    def test_the_words_read(self):
        """One copy, in the show's roman (or the plain face where the roman cannot be read), in one colour beside its
        picture, never doubled, and no beam crosses the letters."""
        worded = [c for c in SUNG if getattr(c, "text", None) and role(c) != "-"]
        self.assertGreaterEqual(sum(song.FONT in c.label for c in worded), 10)
        for cue in worded:
            self.assertTrue(song.FONT in cue.label or song.PLAIN in cue.label, cue.label)
            self.assertNotIn("double", cue.label)
            fans = song.low_fans(("white",))
            self.assertLess(max(p[1] for p in fans if p[2]), -170)
            letters = song.word(cue.text, "white", 100, 130, y=-95)
            self.assertGreater(min(p[1] for p in letters if p[2]), max(p[1] for p in fans if p[2]), cue.label)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["a1"].text, song.LINES["a1"][1])
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("sun" in c.names for c in cues if role(c) == "a1"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.CREDITS + (" ".join(song.TITLE_LINES),)]
        self.assertGreaterEqual(len(mine), 20)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 45)
        self.assertGreater(len(pictures), 10 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in SHORT:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:00.9", report)                 # the first line, bar 0, beat 2
        for w in SHORT:
            self.assertNotRegex(report.lower(), rf"\b{w}\b")
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.CREDITS) | {" ".join(song.TITLE_LINES)}
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 2)
        for text in texts:
            self.assertIn(text, ok, text)

    def test_the_artist_is_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            title = cues[-2]
            self.assertEqual(title.text, " ".join(song.TITLE_LINES))
            for cue in credits + [title]:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after drawing in
                self.assertGreaterEqual(len(cue.points), 70, cue.text)
                self.assertTrue(cue.cnf[5] and cue.cnf[11] >= 200, cue.text)          # breathing and swaying
                fan_top = max(p[1] for p in song.credit_fans(("white", "white")))       # the beams stay under the name
                name = [p for p in cue.points if p[2] and p[1] > fan_top]
                self.assertGreaterEqual(len(name), 30, cue.text)
                self.assertGreater(min(p[1] for p in name), fan_top + 20, cue.text)

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
