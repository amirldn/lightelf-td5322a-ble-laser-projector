"""The show for 'trampoline' (shows/tracks/trampoline.py): it must fit the projector, stay on the song's measured grid
(168 BPM, not the analyser's 112; the first downbeat half a beat before the kick grid's first beat), never sit still,
put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a frame, no size
pulse on a frame that is gone within a bar and a half), give every sung line a picture on its words, bring the jump
back with more rays each time, keep the rainbow for the peak and each section to its own colours before it, keep
blocked words off the wall and beams out of the letters, give eight bars to the haze, and thank the artists. The
lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section headers, forty-one short
lines): the song's words are not in this repo."""

import hashlib
import math
import random
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, motion
from shows.tracks import trampoline as song

SHORT = "vil lix tiz fiz lat tav tix vat yit jil zet jat".split()       # placeholder words, short and cheap to draw


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` short words, each line its own."""
    return " ".join(SHORT[(n * 5 + i * 7) % len(SHORT)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(41)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
ROLES = [s.role for s in song.slots(PAGE)[0] if s.role not in song.COVERED]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = ((0, 0), (2, 3.25), (34, 3), (87, 0), (110, 0))     # the jump: more rays every time
COLOURS = {(0, 2): {"blue", "white"}, (2, 9): {"cyan", "blue", "white"}, (9, 14): {"purple", "red", "white"},
           (14, 26): {"red", "yellow", "white"}, (26, 34): {"purple", "white"}, (34, 50): {"red", "yellow"},
           (50, 54): {"blue", "cyan"}, (54, 61): {"blue", "cyan", "white"}, (61, 66): {"cyan", "white"},
           (66, 69.75): {"yellow", "white"}, (69.75, 78): {"yellow", "purple", "white"}, (78, 86): {"white", "blue"},
           (102, 118): {"yellow", "white", "red"}}
NAMES = {v: k for k, v in art.COLORS.items()}


def colours(cue: show.Cue) -> set:
    return {p[2] for p in cue.points if p[2]}


def named(cue: show.Cue) -> set:
    return {NAMES.get(c, c) for c in colours(cue)}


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


def rays(cue) -> int:
    """Beams in a frame springing up from the trampoline's two ends (the motif's light)."""
    return sum(1 for a, b in zip(cue.points, cue.points[1:])
               if b[2] and abs(abs(a[0]) - 215) < 3 and abs(a[1] + 195) < 3 and math.dist(a[:2], b[:2]) > 100)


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
        self.assertEqual((song.TITLE, song.ARTIST), ("trampoline", "piri, t.o"))

    def test_its_pictures_are_in_the_shared_kit(self):
        self.assertEqual(set(song.MINE), {"trampoline", "burning_tree", "ice_cube", "gold_bar"})
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)
                self.assertLessEqual(max(abs(v) for _, stroke in icons.ICONS[name].draw(k) for p in stroke for v in p), 100, name)

    def test_the_pictures_it_borrows_are_there_or_stand_ins_are(self):
        song._kit()
        for name, stand_in in song.BORROWED.items():
            self.assertIn(name, icons.ICONS, name)
            self.assertIn(stand_in, icons.ICONS, stand_in)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """168 BPM (the analyser's 112 is two thirds of it); the beat comes in, drops, stops and comes back on these
        bar lines."""
        self.assertAlmostEqual(song.BPM, 168.0, places=2)
        self.assertAlmostEqual(bar(0), 0.009, places=3)
        self.assertAlmostEqual(bar(2), 2.87, places=1)            # the beat comes in
        self.assertAlmostEqual(bar(34), 48.58, places=1)          # drop 1
        self.assertAlmostEqual(bar(78), 111.4, places=1)          # the beat stops: the break
        self.assertAlmostEqual(bar(86), 122.87, places=1)         # drop 2
        self.assertAlmostEqual(bar(song.END), 168.6, places=1)
        self.assertIn("RAINBOW", song.where(bar(86) + 0.1))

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
            self.assertLess(cues[0].at, 0.5)                     # lit from the first downbeat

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
        self.assertGreaterEqual(len(lists), 40)
        self.assertGreaterEqual(len(lists) + len(figures), 60)


class Drops(unittest.TestCase):
    def test_star_opens_on_the_kick_before_the_jump(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < .001)
                riser, flash, jump = cues[i - 1:i + 2]
                self.assertTrue(show.is_program(flash))
                self.assertEqual(len(flash.scenes), 4)
                self.assertIn("trampoline", jump.names)
                self.assertGreaterEqual(jump.send_start - flash.at, .35)
                # Last step is stored first. It must still be dark just before the hit.
                self.assertEqual(riser.scenes[0].group, "dots")
                self.assertLessEqual(sum(s.seconds for s in riser.scenes[1:]), flash.at - riser.at - .10)
                self.assertGreater(sum(s.seconds for s in riser.scenes), flash.at - riser.at)

    def test_a_riser_runs_into_every_drop(self):
        for n in song.DROPS:
            before = [c for c in SUNG if bar(n - 2) <= c.at < bar(n) and show.is_program(c)]
            self.assertTrue(any(c.label.startswith("Riser") for c in before), n)

    def test_the_jump_comes_back_with_more_rays_each_time(self):
        for cues in (SUNG, OURS):
            hits = [at(cues, n, beat)[0] for n, beat in MOTIF]
            for cue in hits:
                self.assertIn("trampoline", cue.names, cue.label)
            counts = [rays(c) for c in hits]
            self.assertEqual(counts, [4, 8, 12, 20, 24])                       # more rays every time
            self.assertLessEqual(max(len(colours(c)) for c in hits[:3]), 2)     # one colour and white before the peak
            self.assertGreaterEqual(len(colours(hits[3])), 6)                   # every colour at the peak
            self.assertIn("knot", hits[3].names)                                # the A-Knot the sun at the peak
            self.assertIn("sun", hits[4].names)                                 # the real sun at the landing

    def test_the_end_answers_the_intro(self):
        for cues in (SUNG, OURS):
            end = next(c for c in cues if "END OF THE STORY" in c.label)
            self.assertIn("trampoline", cues[0].names)
            self.assertGreater(end.at, bar(song.PEAK))
            self.assertGreater(rays(end), rays(cues[0]))

    def test_the_rainbow_waits_for_the_peak(self):
        peak, after = bar(song.PEAK) - 0.01, bar(song.AFTER) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes if s.group != "dots"}) > 3
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and not builtin(c)]
            self.assertFalse([c.label for c in lists if (c.at < peak or c.at >= after) and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) or many(c) for c in lists if peak <= c.at < after), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak or c.at >= after:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if peak <= c.at < after), 4)

    def test_each_section_keeps_its_own_colours(self):
        """Night, fire, haze, water, ice, gold, as the docstring's plan says."""
        for cues in (SUNG, OURS):
            for (first, last), allowed in COLOURS.items():
                for c in cues:
                    if c.kind == show.FRAME and bar(first) - 0.01 <= c.at < bar(last) - 0.01 and "Riser" not in c.label:
                        self.assertLessEqual(named(c), allowed, c.label)


class Literal(unittest.TestCase):
    """Where a line names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_lines_get_what_they_name(self):
        want = {"a0": "bed", "a1": "trampoline", "a2": "trampoline", "a3": "trampoline", "a4": "constellation",
                "a5": "storm_cloud", "a6": "burning_tree", "a7": "burning_tree", "b0": "flame", "b1": "heart",
                "b3": "heart_arrow", "c0": "snooze", "c1": "wave", "c2": "swimmer", "c3": "swimmer", "c4": "ice_cube",
                "c5": "palm_sunset", "c6": "gold_bar", "c7": "house", "d1": "jigsaw_heart", "e3": "wings",
                "f0": "note", "g4": "trampoline"}
        for cues in (SUNG, OURS):
            for r, name in want.items():
                cue = next(c for c in cues if role(c) == r)
                self.assertIn(name, cue.names, cue.label)

    def test_the_projectors_own_animations_score_the_story(self):
        looks = {c.look: c for c in SUNG if builtin(c)}
        self.assertEqual(set(looks), {"prog:animation_a:23", "prog:animation_a:27", "prog:animation_a:37"})
        self.assertTrue(bar(34) < looks["prog:animation_a:23"].at < bar(50))      # the comet, in drop 1
        self.assertGreater(looks["prog:animation_a:37"].at, bar(song.PEAK))       # the dove, at the peak


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len(set(knots)))
        drawn_in = [c for c in SUNG if "knot" in getattr(c, "names", ()) and not getattr(c, "look", None)]
        self.assertGreaterEqual(len(drawn_in), 2)                         # drawn in, and drawn into the motif

    def test_the_line_looks_are_many_and_away_from_the_last_songs(self):
        lines = set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:") + self.looks("reel:"))
        self.assertGreaterEqual(len(lines), 25)
        recent = {"geo:rose_3", "geo:rose_4", "geo:rose_5", "geo:spirograph_7_2", "geo:spirograph_8_3", "geo:torus_3_7",
                  "geo:trefoil", "geo:lissajous_3_2", "geo:lissajous_5_4", "geo:nested_hexagons", "geo:nested_triangles",
                  "seq:cone_breath", "seq:fan_build", "haze:fan_swing", "haze:searchlights", "haze:laser_harp",
                  "haze:double_helix", "geo:infinity", "geo:moire_flip", "haze:scissor_planes", "seq:blade_duel",
                  "reel:cross_curtain", "geo:horizon_grid", "haze:warp", "geo:star_7_3", "geo:star_9_4",
                  "seq:supernova", "seq:galaxy", "seq:tunnel_run"}
        self.assertFalse(recent & lines)
        bounce = {"haze:ladder_climb", "haze:ceiling_and_floor", "seq:firework", "seq:volley_gold"}
        self.assertTrue(bounce <= lines)                                  # the signature: things that spring up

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

    def test_a_drop_phrase_gets_a_haze_sweep_one_time_in_three_by_a_seeded_roll(self):
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROP_PHRASES
                                                if random.Random(f"trampoline:{n}").random() < 1 / 3))
        rolls = [n for slug in "abcdefghij" for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 30)                                         # sometimes, not always
        sweeps = [c for c in SUNG if c.label.startswith("A haze sweep")]
        self.assertEqual(len(sweeps), len(song.HAZE_DROPS))


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_out_by_its_place(self):
        table, notes = song.slots(PAGE)
        for letter, phrases in song.PHRASES.items():
            for k, (*_, index) in enumerate(phrases):
                self.assertEqual(TABLE[f"{letter}{k}"].text, line(index))
        self.assertEqual(notes, [])
        self.assertEqual(sorted(p[-1] for phrases in song.PHRASES.values() for p in phrases), list(range(41)))
        short, notes = song.slots("\n".join(line(n) for n in range(8)))
        self.assertTrue(notes)                                   # a short page: the missing lines are pictures only

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "trampoline-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(notes, [])
            self.assertEqual(song.score().missed, [])
            worded = [c for c in song.cues() if getattr(c, "text", None) and role(c) not in ("-", "g7")]
            self.assertGreaterEqual(len(worded), 15)

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own whole on its measured onset."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for r in ROLES:
                slot, mine = table[r], [c for c in cues if role(c) == r]
                self.assertTrue(mine, r)
                self.assertTrue(all(c.names for c in mine), r)
                self.assertTrue(any(abs(c.at - bar(slot.bar)) < 0.01 for c in mine), r)
                for cue in mine:
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", r)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=r)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the picture of some lines."""
        def first(r):
            c = next(c for c in SUNG if role(c) == r)
            b = (c.at - song.BAR0) / BAR
            return int(b + 1e-6), round(b % 1 * 4, 2) % 4
        self.assertEqual(first("a0"), (2, 0.25))
        self.assertEqual(first("a1"), (2, 3.25))
        self.assertEqual(first("a7"), (15, 3.25))
        self.assertEqual(first("b0"), (18, 0.5))
        self.assertEqual(first("c0"), (54, 0.25))
        self.assertEqual(first("d0"), (69, 3.25))
        self.assertEqual(first("e0"), (78, 0.25))
        self.assertEqual(first("f0"), (88, 0.25))
        self.assertEqual(first("g0"), (102, 0.0))
        self.assertEqual(first("g7"), (116, 0.25))

    def test_the_hook_never_looks_the_same_twice(self):
        roles = {row[0] for row in song.HOOK}
        frames = [c for c in SUNG if role(c) in roles]
        self.assertEqual(len(frames), len(song.HOOK))
        self.assertEqual(len({(tuple(sorted(colours(c))), tuple(c.names)) for c in frames}), len(frames))
        self.assertGreaterEqual(len({c.names for c in frames}), len(frames) - 1)  # at most one picture comes back, recoloured

    def test_the_words_read(self):
        """One copy, in the show's serif (or the plain face where the serif cannot be read), in one colour under its
        picture, never doubled, and no beam crosses the letters."""
        worded = [c for c in SUNG if getattr(c, "text", None) and role(c) not in ("-", "g7")]
        self.assertGreaterEqual(sum(song.FONT in c.label for c in worded), 8)
        beams = [p for p in song.bed(("white",)) if p[2]]
        sway = 40 * 255 / 255                                    # the firmware warp's reach at its hardest
        for cue in worded:
            self.assertTrue(song.FONT in cue.label or song.PLAIN in cue.label, cue.label)
            self.assertNotIn("double", cue.label)
            self.assertEqual(len({p[2] for p in cue.points if p[2] and -175 < p[1] < -40 and abs(p[0]) < 235}), 1, cue.label)
        for text in [c.text for c in worded] + ["W" * 12, "TRAMPOLINES"]:          # the longest words too
            letters = [p for p in song.word(text, "white", 100, 120, song.WORD_WIDTH, y=-110) if p[2]]
            top, side = max(p[1] for p in letters), max(abs(p[0]) for p in letters) + sway
            for p in beams:                                      # every beam point is under the letters or out beyond them
                self.assertTrue(p[1] < min(q[1] for q in letters) - 20 or abs(p[0]) > side, (text, p))
            self.assertLess(top, -40, text)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["a0"].text, song.LINES["a0"][1])
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("bed" in c.names for c in cues if role(c) == "a0"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.CREDITS + (song.TITLE_WORD,)]
        self.assertGreaterEqual(len(mine), 15)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 40)
        self.assertGreater(len(pictures), 8 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in SHORT:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:03.0", report)                 # the first line, bar 2, beat 0.25
        for w in SHORT:
            self.assertNotRegex(report.lower(), rf"\b{w}\b")
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(song.CREDITS) | {song.TITLE_WORD}
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 4)
        for text in texts:
            self.assertIn(text, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            title = next(c for c in cues if role(c) == "g7")
            self.assertEqual(title.text, song.TITLE_WORD)
            self.assertEqual(cues[-2].text, song.TITLE_WORD)                          # the title is the last word
            self.assertGreater(cues.index(title), cues.index(credits[-1]))
            for cue in credits + [title]:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after drawing in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertTrue(cue.cnf[5] and cue.cnf[11] >= 200, cue.text)          # breathing and swaying
                fan_top = max(p[1] for p in song.credit_fans(("white", "white")))       # the beams stay under the name
                name = [p for p in cue.points if p[2] and p[1] > fan_top]
                self.assertGreaterEqual(len(name), 15, cue.text)
                self.assertGreater(min(p[1] for p in name), fan_top + 20, cue.text)

    def test_the_title_bookends_the_show(self):
        for cues in (OURS, SUNG):
            titles = [c for c in cues if getattr(c, "text", None) == song.TITLE_WORD]
            self.assertEqual(len(titles), 2)
            self.assertLess(titles[0].at, bar(2))

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
