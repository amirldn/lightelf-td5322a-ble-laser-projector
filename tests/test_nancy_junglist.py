"""The Nancy Junglist show (shows/tracks/nancy_junglist.py): it must fit the projector, stay on the song's measured
grid (175 BPM, bar 0 at 0.697 s), never sit still, put ONE whole frame on the wall for every moment that has to be
seen (nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give
every sung line a picture (or the chant word) on its onset, bring the motif (the sound system) back every time
and bigger, keep the rainbow for the peak, keep blocked words off the wall, give the second build to beams in the
haze, highlight the verse answers and the chant, and thank the
artists. The lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section headers,
fifty-eight lines): the song's words are not in this repo."""

import hashlib
import random
import re
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, library, motion, songs
from shows.tracks import nancy_junglist as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 7) -> str:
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


def in_builtin(t: float) -> bool:
    return any(bar(a) - 0.01 <= t < bar(b) - 0.01 for a, b in song.BUILTINS)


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

    def test_it_ends_dark_before_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION - 0.5)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Nancy Junglist", "JAEL, Sister Nancy"))
        self.assertEqual(songs.BESPOKE["nancy-junglist"], "shows.tracks.nancy_junglist")

    def test_its_pictures_are_in_the_shared_kit(self):
        self.assertEqual(set(song.MINE), {"singer", "sound_system", "lion"})
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """175 BPM; the bass lands on bars 24, 80 and 112 (kicks measured at 33.609, 110.409, 154.298 s)."""
        self.assertAlmostEqual(song.BPM, 175.0)
        self.assertAlmostEqual(bar(0), 0.697, places=3)
        self.assertAlmostEqual(bar(24), 33.61, places=2)
        self.assertAlmostEqual(bar(80), 110.41, places=2)
        self.assertAlmostEqual(bar(112), 154.30, places=2)
        self.assertLess(bar(160), song.DURATION + 0.5)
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
        for cue in SUNG + OURS:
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

    def test_the_drops_change_at_least_every_bar_and_a_beat(self):
        """Outside the risers, the dark before a hit and the projector's own animations (each plays for two bars);
        a beam list itself changes every two beats inside that."""
        for first, last in ((24, 56), (80, 112), (112, 126), (128, 143)):
            near = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(near, near[1:]):
                if "Riser" in a.label or a.kind == show.BLACKOUT or in_builtin(a.at):
                    continue
                self.assertLessEqual(b.at - a.at, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")


class Drops(unittest.TestCase):
    def test_program_opens_at_each_kick_with_no_partial_drawing_on_the_runway(self):
        for cues in (SUNG, OURS):
            first_shapes = set()
            for n, kick in zip(song.DROPS, (33.609, 110.409, 154.298, 176.240), strict=True):
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < 1e-6)
                before, hit, response = cues[i - 1:i + 2]
                self.assertAlmostEqual(hit.at, kick, delta=.005)
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - before.at, 1.1)
                self.assertTrue(show.is_program(hit))
                self.assertEqual(len(hit.commands), 2)  # upload in the dark, then enter Program on the kick
                self.assertGreaterEqual(hit.slack, .1)
                self.assertGreaterEqual(len(hit.scenes), 10 if n == song.PEAK else 8)
                first = hit.scenes[1]  # physical playback order starts at the second scene
                first_shapes.add((first.group, first.picture))
                self.assertNotEqual(first.group, "dots")
                self.assertFalse(any(first.channels.get(ch) for ch in ("size", "zoom", "draw", "vflip", "hflip")))
                self.assertGreaterEqual(response.send_start - hit.at, .85)
                self.assertIn("sound_system", response.names)
                self.assertGreaterEqual(len(response.points), 80)
                self.assertLess(response.at, bar(n + 2))
            self.assertEqual(len(first_shapes), 4)

    def test_the_attack_returns_in_reverse_inside_the_first_eight_bars(self):
        def sequence(c):
            return [(sc.group, sc.picture, sc.channels) for sc in c.scenes[1:] + c.scenes[:1]]

        for n in song.DROPS:
            phrase = [c for c in SUNG if bar(n) <= c.at < bar(n + 8)]
            self.assertGreaterEqual(len(phrase), 7)
            self.assertIn(sequence(phrase[0])[::-1], [sequence(c) for c in phrase[1:] if show.is_program(c)])

    def test_a_riser_climbs_into_the_builds_drops(self):
        for n in (24, 80, 128):
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 3) < c.at < bar(n) and "Riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_escalates_to_the_rainbow(self):
        stack = lambda c: c.kind == show.FRAME and "sound_system" in getattr(c, "names", ())
        hits = [next(c for c in SUNG if stack(c) and bar(n) - 0.01 <= c.at < bar(n + 1)) for n in song.MOTIF]
        looks = [(tuple(sorted(colours(c))), len(c.points) // 8, c.label) for c in hits]
        self.assertEqual(len(set(looks)), len(looks))
        drops = [hits[song.MOTIF.index(n)] for n in (25, 81, 129)]          # in beams; the rainbow last
        self.assertEqual(len(colours(drops[2])), 6)
        self.assertLess(len(hits[0].points), len(drops[2].points))
        self.assertIn("knot", hits[song.MOTIF.index(25)].names)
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
        self.assertEqual(notes, [])
        self.assertEqual(len(set(song.PAGE.values())), song.PAGE_LINES)

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "nancy-junglist-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            self.assertTrue(all(s.text for s in song.slots()[0]))
            self.assertEqual(song.slots()[1], [])
            self.assertEqual(song.score().missed, [])

    def test_every_line_gets_a_picture_on_its_onset(self):
        """With the lyrics page and without it: every line has a cue of its own on the line's measured onset (a
        frame whole then, or a list starting then), and every frame of the line is whole while it is sung (plus a
        little), one part, on its moment. The first line (sung from 0.24 s) is whole on the first downbeat; the
        builds' last lines are the risers; the haze build's lines are haze looks."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                onset = bar(slot.bar)
                if role == song.OPENING:
                    self.assertAlmostEqual(mine[0].at, bar(0), places=6)
                    self.assertIn("singer", mine[0].names)
                    continue
                if role in song.RISEN:
                    self.assertEqual(len(mine), 1, role)
                    self.assertIn("Riser", mine[0].label)
                    self.assertAlmostEqual(mine[0].at, onset, places=6)
                    continue
                if role in song.HAZED:
                    self.assertEqual(len(mine), 1, role)
                    self.assertTrue(mine[0].look.startswith("haze:"), role)
                    self.assertAlmostEqual(mine[0].at, onset, places=6)
                    continue
                self.assertTrue(any(c.names or getattr(c, "text", None) for c in mine), role)
                self.assertTrue(any(abs(c.at - onset) < 0.01 and (c.names or getattr(c, "text", None)) for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 2) * BEAT, role)
                    for when, k, how in getattr(cue, "lands", []):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some lines."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(round(b, 4) // 1), round(b % 1 * 4, 2) % 4, c.names
        self.assertEqual(first("v0"), (0, 0.0, ("singer",)))
        self.assertEqual(first("v1"), (1, 3.65, ("question",)))
        self.assertEqual(first("v6"), (11, 3.75, ("sprout",)))
        self.assertEqual(first("v7"), (13, 2.25, ("galaxy",)))             # the projector's own galaxy
        self.assertEqual(first("d2"), (28, 0.0, ("speaker",)))
        self.assertEqual(first("w0"), (55, 2.65, ("singer",)))             # sung over the drop's last bar
        self.assertEqual(first("w7"), (69, 2.25, ("flowers",)))
        self.assertEqual(first("e4"), (88, 0.0, ("winged_lion",)))
        self.assertEqual(first("t0"), (143, 2.0, ("microphone",)))
        self.assertEqual(first("t1"), (144, 1.25, ("singer",)))

    def test_the_chant_word_never_looks_the_same_twice(self):
        words = [c for c in SUNG if getattr(c, "role", None) in song.CHANT_SPOTS and getattr(c, "text", None)]
        self.assertEqual(len(words), len(song.CHANT_SPOTS))
        self.assertEqual(len({c.label.split(": the chant word ", 1)[1] for c in words}), len(words))
        self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in words}), len(words))
        self.assertTrue(all(f"({song.CHANT_FONT})" in c.label for c in words))

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets a picture instead."""
        target = song.key_word(TABLE["d1"].text)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any(c.names for c in cues if getattr(c, "role", None) == "d1"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_the_verse_answers_and_chant_are_private_and_readable(self):
        expected = dict.fromkeys(song.CHANT_SPOTS, 0)
        expected.update(v3=-1, v6=-1, w2=-4, w4=-7, w5=-1)
        cases = [(SUNG, TABLE)]
        if song.LYRICS_FILE.is_file():
            cases.append((song.cues(), {s.role: s for s in song.slots()[0]}))
        for cues, table in cases:
            words = [c for c in cues if getattr(c, "text", None) and getattr(c, "role", None) in expected]
            self.assertCountEqual([c.role for c in words], expected.keys())
            for cue in words:
                self.assertEqual(cue.text, song.key_word(table[cue.role].text, expected[cue.role]))
                if cue.role not in song.CHANT_SPOTS:
                    self.assertGreaterEqual(cues[cues.index(cue) + 1].send_start - cue.at, .3)

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 55)
        self.assertGreater(len(pictures), 3 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:22.6", report)                 # the build's first chant, bar 16
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(1), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set()
        for text in song.OWN_WORDS + song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$']+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 6)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$']+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_then_the_title_then_the_motif_and_the_knot(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS + (song.CREDIT_TITLE,) and c.at > bar(144)]
            self.assertEqual([c.text for c in credits], list(song.CREDITS) + [song.CREDIT_TITLE])
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after it draws in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertGreaterEqual(cue.cnf[11], 200, cue.text)
            self.assertIn("sound_system", cues[-2].names)
            self.assertIn("knot", cues[-2].names)

    def test_the_name_is_handwritten_twice_and_differently(self):
        names = [c for c in SUNG if getattr(c, "text", None) == song.WORD]
        self.assertEqual(len(names), 2)
        self.assertTrue(all(f"({song.NAME_FONT}" in c.label for c in names))
        self.assertNotEqual(colours(names[0]), colours(names[1]))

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
        drawn_in = [c for c in SUNG if "drawing itself in" in c.label or "drawing themselves in" in c.label]   # brand.knot_partial
        self.assertGreaterEqual(len(drawn_in), 2)
        self.assertGreaterEqual(sum("knot" in getattr(c, "names", ()) for c in SUNG), 9)       # mixed into the pictures too

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 3)
        for cue in BUILTIN:
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 1.75 * BAR - 0.01, cue.label)
        spans = [((c.at - song.BAR0) / BAR, (SUNG[SUNG.index(c) + 1].at - song.BAR0) / BAR) for c in BUILTIN]
        self.assertEqual(len(spans), len(song.BUILTINS))
        for (a, b), (x, y) in zip(spans, song.BUILTINS):
            self.assertAlmostEqual(a, x, places=3)
            self.assertAlmostEqual(b, y, places=3)

    def test_a_wide_range_of_line_looks(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.split(":")[0] in ("geo", "seq", "haze", "reel")}), 16)

    def test_nothing_reserved_for_other_shows(self):
        for i in self.looks:
            self.assertNotIn("reserved", library.get(i).base, i)

    def test_the_second_build_is_beams_in_the_haze(self):
        """Eight bars with no picture and no word on the wall: only haze looks and beam lists."""
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        cues = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
        self.assertGreaterEqual(len(cues), 7)
        for cue in cues:
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "").startswith("haze:"), cue.label)
                self.assertFalse(getattr(cue, "text", None) or getattr(cue, "names", ()), cue.label)

    def test_each_drop_draws_its_haze_sweep_reproducibly(self):
        ends = dict(zip(song.DROPS, song.DROPS[1:] + (144,)))
        for n in song.DROPS:
            self.assertEqual(song.HAZE_SWEEPS[n], random.Random(f"nancy-junglist:{n}").random() < 1 / 3)
            sweeps = [c for c in SUNG if "haze sweep" in c.label and bar(n) <= c.at < bar(ends[n])]
            self.assertEqual(bool(sweeps), song.HAZE_SWEEPS[n], n)

    def test_no_beam_crosses_a_word(self):
        """The rules, rays and bursts round a word stay clear of its letters: no lit segment that is not part of
        the lettering passes through the box the letters fill."""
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
