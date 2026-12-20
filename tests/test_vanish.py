"""The show for 'Vanish' (shows/tracks/vanish.py): it must fit the projector, stay on the song's measured grid
(135 BPM: the bass lands on bars 34, 66 and 74 of it), never sit still, put ONE whole frame on the wall for every
moment that has to be seen (nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar
and a half), give every sung line a picture on its words, bring the ghost back with more rays each time, keep the
rainbow for the peak and each section to its own colours before it, keep blocked words off the wall and beams out
of the letters, give eight bars to the haze, and thank the artists. The lyric tests use neutral placeholder text
shaped like the pasted lyrics page (no section headers, thirty-one short lines): the song's words are not in this
repo."""

import hashlib
import math
import random
import unittest
from pathlib import Path

from lightelf import art, show
from shows import icons, motion
from shows.tracks import vanish as song

SHORT = "vil lix tiz fiz lat tav tix vat yit jil zet jat".split()       # placeholder words, short and cheap to draw


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` short words, each line its own."""
    return " ".join(SHORT[(n * 5 + i * 7) % len(SHORT)] for i in range(words)).capitalize()


PAGE = "\n".join(["# a pasted page", ""] + [line(n) for n in range(31)])
OURS = song.cues(lyrics="")                # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)              # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
ROLES = [s.role for s in song.slots(PAGE)[0] if s.role not in song.COVERED]
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
MOTIF = ((0, 0.75), (16, 0), (35, 0), (50, 0), (75, 0), (98, 0))     # the two drop ghosts follow the bursts
COLOURS = {(0, 7): {"blue", "white"}, (7, 16): {"yellow", "white", "blue"}, (16, 27): {"green", "white"},
           (27, 34): {"purple", "white"}, (34, 50): {"green", "purple"}, (50, 66): {"cyan", "green", "white"},
           (66, 74): {"white", "blue"}, (90, 106): {"white", "purple", "green"}}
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
    """The motif's rays in a frame: dashes that start on the ring round the ghost and head out."""
    def outward(a, b):
        r, d = math.hypot(a[0], a[1]), math.dist(a[:2], b[:2])
        return d > 30 and ((b[0] - a[0]) * a[0] + (b[1] - a[1]) * a[1]) / (r * d) > 0.98
    return sum(1 for a, b in zip(cue.points, cue.points[1:])
               if not a[2] and b[2] and abs(math.hypot(a[0], a[1]) - song.RAY_START) < 3 and outward(a, b))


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

    def test_it_ends_dark_before_the_song_stops(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertAlmostEqual(SUNG[-1].at, bar(song.END), places=3)
        self.assertLess(SUNG[-1].at, song.DURATION)
        self.assertGreater(SUNG[-1].at, song.DURATION - 0.5)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Vanish", "MPH, Nevve"))

    def test_its_pictures_are_in_the_shared_kit(self):
        self.assertEqual(set(song.MINE), {"ghost", "poof"})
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
        """135 BPM, as the analyser said (not two thirds of it): the bass comes in, leaves and comes back on these
        bar lines."""
        self.assertAlmostEqual(song.BPM, 135.0, places=2)
        self.assertAlmostEqual(bar(0), 0.018, places=3)
        self.assertAlmostEqual(bar(34), 60.46, places=1)          # drop 1: the bass comes in
        self.assertAlmostEqual(bar(66), 117.35, places=1)         # the bass goes: the haze
        self.assertAlmostEqual(bar(74), 131.57, places=1)         # drop 2
        self.assertAlmostEqual(bar(106), 188.4, places=0)         # the song stops
        self.assertIn("RAINBOW", song.where(bar(74) + 0.1))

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
            self.assertLess(cues[0].at, 0.5)                     # lit from the first sung word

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
        self.assertGreaterEqual(len(lists) + len(figures), 55)

    def test_drop_pictures_are_lean(self):
        """At this tempo a picture between the lines of a drop is small, so the beams around it can come quickly."""
        for cue in SUNG:
            if cue.kind == show.FRAME and cue.label.startswith(("Drop 1:", "Rainbow:")) and not getattr(cue, "look", None):
                self.assertLessEqual(len(cue.points), 45, cue.label)


class Drops(unittest.TestCase):
    def test_every_drop_starts_dark_then_hits_immediately_with_a_full_size_burst(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                with self.subTest(bar=n):
                    index = next(i for i, cue in enumerate(cues) if math.isclose(cue.at, bar(n), abs_tol=1e-6))
                    blackout, accent, ghost = cues[index - 1:index + 2]
                    self.assertEqual(blackout.kind, show.BLACKOUT)
                    self.assertGreaterEqual(accent.at - blackout.at, 0.75)
                    self.assertTrue(show.is_program(accent))
                    self.assertEqual(len(accent.commands), 2)  # load the burst while dark, then enter Program mode

                    first = accent.scenes[1]  # a multi-scene Program list starts at its second slot
                    self.assertEqual((first.group, first.picture), ("lines", motion.STAR12))
                    self.assertEqual(first.channels.get("size", 0), 0)
                    self.assertLess(first.channels.get("draw", 0), 128)
                    self.assertGreaterEqual(first.seconds, 0.15)

                    self.assertEqual(ghost.kind, show.FRAME)
                    self.assertIn("ghost", ghost.names)
                    self.assertGreaterEqual(ghost.send_start - accent.at, 0.5)
                    self.assertAlmostEqual(ghost.at, bar(n + 1), places=3)

    def test_a_riser_runs_into_every_drop(self):
        for n in song.DROPS:
            before = [c for c in SUNG if bar(n - 2) <= c.at < bar(n) and show.is_program(c)]
            self.assertTrue(any(c.label.startswith("Riser") for c in before), n)

    def test_the_ghost_comes_back_with_more_rays_each_time(self):
        for cues in (SUNG, OURS):
            hits = [at(cues, n, beat)[0] for n, beat in MOTIF]
            for cue in hits:
                self.assertIn("ghost", cue.names, cue.label)
            counts = [rays(c) for c in hits]
            self.assertEqual(counts, [4, 8, 12, 16, 20, 24])                       # more rays every time
            self.assertLessEqual(max(len(colours(c)) for c in hits[:4]), 2)     # two colours before the peak
            self.assertGreaterEqual(len(colours(hits[4])), 6)                   # every colour at the peak
            self.assertIn("knot", hits[4].names)                                # the A-Knot its halo at the peak

    def test_the_end_answers_the_intro(self):
        """The ghost fades in at the start; at the end it vanishes, leaving only its eyes, in more rays."""
        for cues in (SUNG, OURS):
            end = next(c for c in cues if "END OF THE STORY" in c.label)
            self.assertIn("ghost", cues[0].names)
            self.assertGreater(end.at, bar(song.AFTER))
            self.assertGreater(rays(end), rays(cues[0]))
            self.assertEqual(icons.ICONS["ghost"].draw(3), song.ghost(3))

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
        """Night, the road, ghost light, the build, drop 1, the chorus over it, the haze, the end, as the plan says."""
        for cues in (SUNG, OURS):
            for (first, last), allowed in COLOURS.items():
                for c in cues:
                    if c.kind == show.FRAME and bar(first) - 0.01 <= c.at < bar(last) - 0.01 and "Riser" not in c.label:
                        self.assertLessEqual(named(c), allowed, c.label)


class Literal(unittest.TestCase):
    """Where a line names a thing or an action, that thing is drawn (not a stand-in like a question mark)."""

    def test_the_lines_get_what_they_name(self):
        want = {"a0": "stairway", "a1": "ton_weight", "a2": "road", "a3": "hand_mirror", "b0": "ghost", "b2": "poof",
                "b3": "mask", "b5": "thinking_head", "b6": "peek", "b7": "peek", "b8": "constellation", "c0": "door",
                "d0": "ghost", "d2": "smoke_plume", "d3": "lips", "d7": "clock_tower", "e1": "moon"}
        for cues in (SUNG, OURS):
            for r, name in want.items():
                mine = [c for c in cues if role(c) == r]
                self.assertTrue(any(name in c.names for c in mine), r)

    def test_the_projectors_own_animations_score_the_story(self):
        looks = {c.look: c for c in SUNG if builtin(c)}
        self.assertEqual(set(looks), {"prog:animation_a:38", "prog:animation_a:46", "prog:animation_b:13"})
        self.assertTrue(bar(34) < looks["prog:animation_a:38"].at < bar(50))      # the bats, in drop 1
        self.assertTrue(bar(song.PEAK) < looks["prog:animation_b:13"].at < bar(song.AFTER))   # the swirl, at the peak
        for cue in looks.values():                                                 # two bars or more each
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 2 * BAR - 0.01, cue.label)


class Variety(unittest.TestCase):
    def looks(self, prefix):
        return [c.look for c in SUNG if (getattr(c, "look", None) or "").startswith(prefix)]

    def test_the_a_knot_comes_in_many_forms_never_the_same_twice(self):
        knots = self.looks("logo:")
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len(set(knots)))
        drawn_in = [c for c in SUNG if "knot" in getattr(c, "names", ()) and not getattr(c, "look", None)]
        self.assertGreaterEqual(len(drawn_in), 3)                         # drawn in, the motif's halo, undrawn

    def test_the_line_looks_are_many_and_away_from_the_last_songs(self):
        lines = set(self.looks("seq:") + self.looks("geo:") + self.looks("haze:") + self.looks("reel:"))
        self.assertGreaterEqual(len(lines), 25)
        recent = {"geo:atom", "geo:cube", "geo:spirograph_5_2", "geo:waves_storm", "geo:cinquefoil", "geo:lissajous_3_2",
                  "geo:moire", "geo:nested_hexagons", "geo:rose_5", "geo:spirograph_8_3", "seq:crackle", "seq:cross_to_star",
                  "seq:firework", "seq:kaleidoscope", "seq:lighthouse", "seq:octagon_gate", "seq:polygon_morph",
                  "seq:star_morph", "seq:tunnel_fall", "seq:volley_gold", "seq:fan_build", "seq:spiral_breath",
                  "haze:beam_vortex", "haze:breathing_cone", "haze:ceiling_and_floor", "haze:corkscrew",
                  "haze:helix_storm", "haze:ladder_climb", "haze:light_sheet_sweep", "haze:scanning_wall",
                  "haze:sunburst_breathe", "haze:triangle_corridor", "haze:tunnel", "haze:beam_sweep", "haze:fan_swing",
                  "haze:laser_harp", "haze:searchlights", "reel:lattice_dense", "reel:radial_star", "reel:rainbow_cross",
                  "reel:single_beam", "reel:star_burst", "reel:corner_beams"}       # trampoline's and Smoke's
        self.assertFalse(recent & lines)
        vanishing = {"seq:iris", "geo:spiral", "haze:portal", "haze:gateway", "geo:nested_squares", "seq:warp"}
        self.assertTrue(vanishing <= lines)                               # the signature: things that go into the distance

    def test_beams_flicker_out_like_a_ghost(self):
        fading = [c for c in SUNG if show.is_program(c) and "flickering out" in c.label]
        self.assertGreaterEqual(len(fading), 3)
        for cue in fading:
            dark = [sc.group == "dots" for sc in cue.scenes]
            self.assertGreater(sum(dark[len(dark) // 2:]), sum(dark[:len(dark) // 2]), cue.label)   # darker as it goes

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
        self.assertEqual(song.HAZE_DROPS, tuple(n for n in song.DROP_PHRASES
                                                if random.Random(f"vanish:{n}").random() < 1 / 3))
        self.assertEqual(song.HAZE_DROPS, (74,))
        rolls = [n for slug in "abcdefghij" for n in song.haze_drops(slug)]
        self.assertTrue(0 < len(rolls) < 20)                                         # sometimes, not always
        sweeps = [c for c in SUNG if c.label.startswith("A haze sweep")]
        self.assertEqual(len(sweeps), len(song.HAZE_DROPS))


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_out_by_its_place(self):
        table, notes = song.slots(PAGE)
        for letter, phrases in song.PHRASES.items():
            for k, (*_, index) in enumerate(phrases):
                self.assertEqual(TABLE[f"{letter}{k}"].text, line(index))
        self.assertEqual(notes, [])
        self.assertEqual(sorted(p[-1] for phrases in song.PHRASES.values() for p in phrases), list(range(31)))
        short, notes = song.slots("\n".join(line(n) for n in range(8)))
        self.assertTrue(notes)                                   # a short page: the missing lines are pictures only

    def test_the_real_page_is_found_and_fits_if_it_is_here(self):
        repo = Path(__file__).resolve().parents[1]
        self.assertEqual(song.LYRICS_FILE, repo / "music" / "vanish-lyrics.txt")
        if song.LYRICS_FILE.is_file():
            self.assertTrue(song.lyrics_source())
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(notes, [])
            self.assertEqual(song.score().missed, [])
            worded = [c for c in song.cues() if getattr(c, "text", None) and role(c) != "-"]
            self.assertGreaterEqual(len(worded), 12)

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
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some lines."""
        def first(r):
            c = next(c for c in SUNG if role(c) == r)
            b = (c.at - song.BAR0) / BAR
            return int(b + 1e-6), round(b % 1 * 4, 2) % 4
        self.assertEqual(first("a0"), (0, 0.75))
        self.assertEqual(first("a2"), (7, 2.75))
        self.assertEqual(first("a3"), (11, 2.75))
        self.assertEqual(first("b0"), (16, 0.0))
        self.assertEqual(first("b1"), (17, 0.75))
        self.assertEqual(first("b5"), (23, 3.75))
        self.assertEqual(first("b8"), (27, 0.0))
        self.assertEqual(first("c2"), (31, 2.5))
        self.assertEqual(first("d0"), (50, 0.0))
        self.assertEqual(first("d5"), (57, 3.75))
        self.assertEqual(first("e0"), (90, 2.0))
        self.assertEqual(first("e3"), (96, 2.0))

    def test_the_title_word_never_looks_the_same_twice(self):
        frames = [c for c in SUNG if role(c) in ("b1", "b4", "d1", "d4")]
        self.assertEqual(len(frames), 4)
        for cue in frames:
            self.assertEqual(cue.text, song.TITLE_WORD)
        self.assertEqual(len({(tuple(sorted(colours(c))), tuple(c.names), c.label) for c in frames}), 4)

    def test_the_night_and_the_question_never_look_the_same_twice(self):
        for rows in (song.NIGHT, song.WHERE):
            roles = {row[0] for row in rows}
            frames = [c for c in SUNG if role(c) in roles]
            self.assertEqual(len(frames), len(rows))
            self.assertEqual(len({(c.names, tuple(sorted(colours(c)))) for c in frames}), len(frames))
            pictures = [(row[2][0][0], row[2][0][1]) for row in rows]
            self.assertEqual(len(set(pictures)), len(pictures))                     # a new picture every time

    def test_the_words_read(self):
        """One copy, in the show's hand (or the plain face where the hand cannot be read), in one colour under its
        picture, never doubled, and no beam crosses the letters."""
        worded = [c for c in SUNG if getattr(c, "text", None) and role(c) != "-"]
        self.assertGreaterEqual(sum(song.FONT in c.label for c in worded), 8)
        beams = [p for p in song.mist(("white",)) if p[2]]
        sway = 40                                                # the firmware warp's reach at its hardest
        for cue in worded:
            self.assertTrue(song.FONT in cue.label or song.PLAIN in cue.label, cue.label)
            self.assertNotIn("double", cue.label)
            self.assertEqual(len({p[2] for p in cue.points if p[2] and -175 < p[1] < -40 and abs(p[0]) < 235}), 1, cue.label)
        for text in [c.text for c in worded] + ["W" * 12, "Wonderings"]:          # the longest words too
            for font in (song.FONT, song.PLAIN):
                letters = [p for p in song.word(text, "white", 100, 130, song.WORD_WIDTH, y=-110, font=font) if p[2]]
                side = max(abs(p[0]) for p in letters) + sway
                for p in beams:                                  # every beam point is under the letters or out beyond them
                    self.assertTrue(p[1] < min(q[1] for q in letters) - 15 or abs(p[0]) > side, (text, font, p))

    def test_the_motifs_rays_stay_off_the_title_word(self):
        """The title word is never drawn inside the ring of rays: they live in frames of their own."""
        for cue in SUNG:
            if getattr(cue, "text", None):
                self.assertEqual(rays(cue), 0, cue.label)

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
            self.assertTrue(any("ton_weight" in c.names for c in cues if role(c) == "a1"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.CREDITS + (song.TITLE_WORD,)]
        self.assertGreaterEqual(len(mine), 10)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z][a-z0-9]*$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 50)
        self.assertGreater(len(pictures), 8 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in SHORT:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_line_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:00.4", report)                 # the first line, bar 0, beat 0.75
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
            title = cues[-2]
            self.assertEqual(title.text, song.TITLE_WORD)                              # the title is the last word
            self.assertGreater(cues.index(title), cues.index(credits[-1]))
            for cue in credits + [title]:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after drawing in
                self.assertGreaterEqual(len(cue.points), 40, cue.text)
                self.assertTrue(cue.cnf[5] and cue.cnf[11] >= 200, cue.text)          # breathing and swaying
            for cue in credits:
                fan_top = max(p[1] for p in song.credit_fans(("white", "white")))       # the beams stay under the name
                name = [p for p in cue.points if p[2] and p[1] > fan_top]
                self.assertGreaterEqual(len(name), 15, cue.text)
                self.assertGreater(min(p[1] for p in name), fan_top + 20, cue.text)

    def test_the_title_bookends_the_show(self):
        for cues in (OURS, SUNG):
            titles = [c for c in cues if getattr(c, "text", None) == song.TITLE_WORD]
            self.assertLess(titles[0].at, bar(4))
            self.assertEqual(titles[-1], cues[-2])

    def test_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 8)


if __name__ == "__main__":
    unittest.main()
