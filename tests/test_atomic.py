"""The atomic show (shows/tracks/atomic.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a frame,
no size pulse on a frame that is gone within a bar and a half), give every sung line a picture on its words, bring
the atom back on every drop and bigger each time, keep the rainbow for the last drop, keep blocked words off the
wall, and thank the artist, then the title. The lyric tests use neutral placeholder text shaped like the pasted
lyrics page (no section headers; one aside in brackets): the song's words are not in this repo."""

import hashlib
import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import atomic

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 48 sung lines, an aside at the end of line 31."""
    return "\n".join(["# a pasted page", ""] + [line(n) + (" (Hup)" if n == 31 else "") for n in range(48)])


PAGE = page()
OURS = atomic.cues(lyrics="")              # the show with no lyrics file
SUNG = atomic.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in atomic.slots(PAGE)[0]}
LINES = ([f"a{k}" for k in range(4)] + [f"b{k}" for k in range(8)] + [f"c{k}" for k in range(12)] + [f"d{k}" for k in range(16)] +
         [f"e{k}" for k in range(8)] + ["again"])
bar, BAR, BEAT = atomic.bar, atomic.BAR, atomic.BEAT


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
            self.assertGreater(len(cues), 120)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(art.frame_bounds(cue.points), 340, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(atomic.score(PAGE).missed, [])
        self.assertEqual(atomic.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, atomic.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(atomic, name), name)
        self.assertEqual((atomic.TITLE, atomic.ARTIST), ("atomic", "Aziya"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("atom", "rings", "lips", "mask", "praying"):
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 60, name)

    def test_the_lyrics_page_is_found_where_the_songs_live(self):
        self.assertEqual(atomic.LYRICS_FILE.parent.name, "music")
        self.assertTrue((atomic.LYRICS_FILE.parent.parent / "shows" / "tracks" / "atomic.py").is_file())


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """151.997 BPM; the kick and sub bass come in on these bar lines."""
        self.assertAlmostEqual(atomic.BPM, 151.997)
        self.assertAlmostEqual(bar(0), 0.874, places=3)
        self.assertAlmostEqual(bar(4), 7.19, places=2)          # drop 1
        self.assertAlmostEqual(bar(28), 45.09, places=2)        # drop 2
        self.assertAlmostEqual(bar(60), 95.61, places=2)        # drop 3
        self.assertAlmostEqual(bar(92), 146.14, places=2)       # the last drop
        self.assertIn("RAINBOW", atomic.where(bar(92) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - atomic.BAR0) / (BEAT / 10)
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
            for a, b in zip(cues, cues[1:]):
                if b.kind == show.FRAME:
                    self.assertGreaterEqual(b.send_start - a.at, motion.SEND_GAP + 0.05, b.label)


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
                held = 2.2 if getattr(a, "text", None) == atomic.WORD and a.at > bar(100) else 2      # the closing title is held to be read
                self.assertLessEqual(b.at - a.at, held * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):           # the projector's own animations move by themselves
                self.assertTrue(motion.moves(cue.scenes) or getattr(cue, "look", "").startswith("prog:"), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar_and_a_bit(self):
        for first, last in ((4, 11), (28, 43), (60, 75), (92, 99)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.35 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")    # a list (its own changes inside) runs 5.2 beats at most


class Drops(unittest.TestCase):
    def test_every_drop_lands_out_of_the_dark(self):
        """A blackout cue before the downbeat, or (where a riser runs right up to it) a frame that is dark first."""
        for n in atomic.DROPS:
            i = next(i for i, c in enumerate(SUNG) if c.kind == show.FRAME and abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            if before.kind == show.BLACKOUT:
                self.assertGreaterEqual(drop.at - drop.seconds - before.at, atomic.BLACKOUT - 0.05, f"bar {n}")
            else:
                dark = next(k for k, p in enumerate(drop.points) if p[2]) - 1
                self.assertGreaterEqual(dark / motion.WIRE, 0.3, f"bar {n}")

    def test_a_riser_runs_into_every_drop(self):
        for n in atomic.DROPS:
            risers = [c for c in SUNG if "Riser" in c.label and bar(n - 2) <= c.at < bar(n)]
            self.assertEqual(len(risers), 1, f"bar {n}")

    def test_the_atom_comes_back_on_every_chorus_drop_and_bigger_each_time(self):
        """Drop 1 is light in the haze (no picture); the three chorus drops land on the atom."""
        hits = [next(c for c in at(SUNG, n) if c.kind == show.FRAME) for n in atomic.DROPS[1:]]
        for cue in hits:
            self.assertIn("atom", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1]) - {art.COLORS["white"]}), 6)           # the whole rainbow, at last
        self.assertLessEqual(max(len(colours(c)) for c in hits[:2]), 3)
        sizes = [sum(1 for p in c.points if p[2]) for c in hits]
        self.assertGreater(sizes[2], sizes[0])
        self.assertIn("atom", at(SUNG, 0, 2.0)[0].names)                               # a spark in the intro
        self.assertTrue(any("heart" in c.label and "atom" in c.names for c in SUNG if c.at > bar(100)))   # round a heart at the end

    def test_the_rainbow_waits_for_the_last_drop(self):
        peak = bar(atomic.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes} - {None}) >= 4
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c)]
            self.assertFalse(any(flowing(c) or many(c) for c in lists if c.at < peak))
            self.assertGreaterEqual(sum(flowing(c) or many(c) for c in lists if c.at >= peak), 2)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)


class Variety(unittest.TestCase):
    """The user's standing ask: every song its own, the A-Knot in many forms, the projector's own animations, a
    wide range of line looks, haze, and words that read."""

    def looks(self, prefix):
        return [c.look for c in SUNG if getattr(c, "look", "").startswith(prefix)]

    def test_the_a_knot_comes_in_four_forms_or_more_never_the_same_twice(self):
        knots = self.looks("logo:") + [c.label for c in SUNG if "knot" in (getattr(c, "names", None) or ())]
        self.assertGreaterEqual(len(set(knots)), 4)
        self.assertEqual(len(self.looks("logo:")), len(set(self.looks("logo:"))))
        drops = [c.at for c in SUNG if getattr(c, "look", "").startswith("logo:")]
        self.assertTrue(all(any(bar(n) <= t < bar(n + 16) for n in atomic.DROPS) for t in drops))     # in the drops

    def test_two_of_the_projectors_own_animations_are_big_moments(self):
        progs = self.looks("prog:animation")
        self.assertGreaterEqual(len(set(progs)), 2)
        for cue in (c for c in SUNG if getattr(c, "look", "").startswith("prog:")):
            nxt = min(c.at for c in SUNG if c.at > cue.at + 1e-6)
            self.assertGreaterEqual(nxt - cue.at, 5 * BEAT, cue.label)                  # held long enough to be seen

    def test_eight_different_line_looks_from_the_library(self):
        lines = {lk for p in ("geo:", "seq:", "haze:", "reel:") for lk in self.looks(p)}
        self.assertGreaterEqual(len(lines), 8)

    def test_drop_one_is_a_haze_section_with_no_picture(self):
        """Eight bars of beams in the haze: few points, long lines, no picture and no word."""
        section = [c for c in SUNG if bar(4) - 0.01 <= c.at < bar(11) + 2.5 * BEAT and c.kind != show.BLACKOUT]   # to the verse's pickup
        self.assertGreaterEqual(len(section), 8)
        for cue in section:
            self.assertFalse(getattr(cue, "names", None) or getattr(cue, "text", None), cue.label)
            if cue.kind == show.FRAME:
                self.assertTrue(cue.look.startswith("haze:"), cue.label)
                self.assertLessEqual(len(cue.points), 40, cue.label)

    def test_a_haze_sweep_in_a_later_drop_on_a_seeded_one_in_three(self):
        draws = {n: atomic.hazy(n) for n in atomic.DROPS[1:]}
        self.assertEqual(draws, {n: atomic.hazy(n) for n in atomic.DROPS[1:]})           # the same every build
        for n, hazy in draws.items():
            swept = [c for c in SUNG if getattr(c, "look", "").startswith("haze:") and bar(n) <= c.at < bar(n + 16)]
            self.assertEqual(bool(swept), hazy, f"bar {n}")

    def test_the_serif_is_only_ever_one_colour(self):
        """A colour a letter breaks a serif up on the wall: Times Roman words are solid, and no word is doubled."""
        for cue in SUNG:
            if cue.kind == show.FRAME and getattr(cue, "text", None):
                if "Times Roman" in cue.label or "Roman Duplex" in cue.label:
                    self.assertNotIn("a colour a letter", cue.label)
                self.assertNotIn("out of register", cue.label)
        for k in range(4):                         # the serif treatments, word alone: one colour each
            word = atomic.word(atomic.WORD, ("red", "green", "white", "gold")[k], 90, font=atomic.TITLE_FONT)
            self.assertEqual(len({p[2] for p in word if p[2]}), 1)


class Sung(unittest.TestCase):
    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = atomic.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len([s for s in table if s.kind == "line"]), 48)
        self.assertEqual(TABLE["a0"].text, line(0))
        self.assertEqual(TABLE["b0"].text, line(4))
        self.assertEqual(TABLE["c0"].text, line(8))
        self.assertEqual(TABLE["d0"].text, line(12))
        self.assertEqual(TABLE["e0"].text, line(16))
        self.assertEqual(TABLE["c4"].text, line(24))
        self.assertEqual(TABLE["d7"].text, line(31))
        self.assertEqual(TABLE["b4"].text, line(32))
        self.assertEqual(TABLE["d8"].text, line(36))
        self.assertEqual(TABLE["c8"].text, line(40))
        self.assertEqual(TABLE["d15"].text, line(47))
        self.assertEqual(TABLE["again"].text, "Hup")

    def test_the_real_page_fits_too_if_it_is_here(self):
        if atomic.LYRICS_FILE.is_file():
            self.assertEqual(atomic.slots()[1], [])
            self.assertEqual(atomic.score().missed, [])
            self.assertEqual(len([s for s in atomic.slots()[0] if s.text]), 49)

    def test_every_sung_line_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: every line has a frame of its own that is whole between the line's
        measured onset and its end (plus a little), and every such frame is one part, whole on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in atomic.slots("")[0]})):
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
            return [(round((c.at - atomic.BAR0) / BEAT % 4, 2), c.names) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("a0"), [(2.6, ("person",)), (1.6, ("people",))])
        self.assertEqual(lands("a2"), [(2.75, ("eye",)), (1.75, ("sparkles",))])
        self.assertEqual(lands("c0")[0], (0.0, ("atom",)))
        self.assertEqual(lands("c2")[0], (2.75, ("praying",)))
        self.assertEqual(lands("e2")[0], (2.25, ("rings",)))
        self.assertEqual(lands("e7"), [(2.25, ("lips",))])
        self.assertEqual(lands("d12")[0][1], ("knot",))                                # the credit, under the A-Knot

    def test_the_title_word_never_looks_the_same_twice(self):
        words = [c for c in SUNG if getattr(c, "text", None) == atomic.WORD]
        self.assertEqual(len(words), 5)
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in words}
        self.assertEqual(len(looks), 5)

    def test_the_post_chorus_tells_a_different_story_each_time(self):
        for i in range(4):
            names = [tuple(c.names) for k in range(4) for c in SUNG if getattr(c, "role", None) == f"d{4 * i + k}"]
            others = [tuple(c.names) for j in range(4) if j != i for k in range(4) for c in SUNG if getattr(c, "role", None) == f"d{4 * j + k}"]
            self.assertNotEqual(names, others[:len(names)])
        firsts = [next(c for c in SUNG if getattr(c, "role", None) == f"d{4 * i + 1}") for i in range(4)]
        self.assertEqual(len({c.names for c in firsts}), 4)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        target = atomic.key_word(TABLE["e2"].text)
        self.assertIn(target, shown)
        blocked = set(atomic.BLOCKED)
        atomic.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(atomic.clean(target))
            cues = atomic.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("rings" in c.names for c in cues if getattr(c, "role", None) == "e2"))
        finally:
            atomic.BLOCKED.clear()
            atomic.BLOCKED.update(blocked)
        for role in ("e5", "e4", "a0", "c1"):          # lines that only ever get pictures
            for cue in SUNG:
                if getattr(cue, "role", None) == role:
                    self.assertIsNone(cue.text, cue.label)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in atomic.OWN_WORDS + atomic.CREDITS]
        self.assertGreaterEqual(len(mine), 10)        # the drops' chorus lines are pictures that spin, no word
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 65)    # drop 1 is light in the haze, no picture
        self.assertGreater(len(pictures), 5 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = atomic.slot_report(PAGE, words=False)
        self.assertIn("0:19.3", report)                 # the first line, beat 3 and a bit of bar 11
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), atomic.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(atomic.OWN_WORDS)
        for text in atomic.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 3)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artist_is_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in atomic.CREDITS]
            self.assertEqual([c.text for c in credits], list(atomic.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.4 * BAR, cue.text)
            titles = [c for c in cues if getattr(c, "text", None) == atomic.WORD and c.at > credits[-1].at]
            self.assertEqual(len(titles), 2)
            after = cues[cues.index(titles[0]) + 1]
            self.assertGreaterEqual(after.send_start - titles[0].at, 1.4 * BAR)
            self.assertIs(cues[-2], titles[-1])
            whole = motion.lettering(atomic.WORD, "Futural", "rainbow", 170, budget=160, width=280)
            self.assertGreaterEqual(len(titles[-1].points), len(whole))       # the last title: the whole word, not thinned
            for title in titles:
                self.assertGreaterEqual(sum(1 for p in title.points if p[2]), 50, title.label)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


if __name__ == "__main__":
    unittest.main()
