"""The Let It Loose show (shows/tracks/let_it_loose.py): it must fit the projector, stay on the song's measured grid,
never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a
frame, no size pulse on a frame that is gone within a bar and a half), give every scored phrase a picture on its
words, bring the knot back on every drop and looser each time, keep the rainbow for the peak, and thank the artist,
then the title. The lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section headers;
one aside): the song's words are not in this repo."""

import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import let_it_loose as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 5) -> str:
    """Placeholder line n: `words` words."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 26 sung lines (the whole record), one with an aside."""
    rows = [line(n, 3 + n % 6) for n in range(26)]
    rows[6] += " (Hup)"
    return "\n".join(["# a pasted page", ""] + rows)


PAGE = page()
OURS = song.cues(lyrics="")              # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT
DROP_SPANS = ((24, 39), (40, 55), (76, 87), (88, 95))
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
        self.assertEqual(song.score(PAGE).missed, [])
        self.assertEqual(song.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, song.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Let It Loose", "MPH"))

    def test_its_pictures_are_in_the_shared_kit_and_its_box(self):
        for name in song.MINE:
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 60, name)
                reach = max(abs(v) for _, stroke in icons.ICONS[name].draw(k) for p in stroke for v in p)
                self.assertLessEqual(reach, 100, f"{name} {k}")

    def test_the_lyrics_page_is_found_where_the_songs_live(self):
        self.assertEqual(song.LYRICS_FILE.parent.name, "music")
        self.assertEqual(song.LYRICS_FILE.name, "let-it-loose-lyrics.txt")
        self.assertTrue((song.LYRICS_FILE.parent.parent / "shows" / "tracks").is_dir())
        self.assertTrue((song.LYRICS_FILE.parent.parent / "shows" / "songs.py").is_file())


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """137.991 BPM from 0.229 s; the bass comes in on bar 24 and back on bars 40, 76 and 88."""
        self.assertAlmostEqual(song.BPM, 137.991)
        self.assertAlmostEqual(bar(0), 0.229, places=3)
        self.assertAlmostEqual(bar(24), 41.97, places=2)
        self.assertAlmostEqual(bar(40), 69.80, places=2)
        self.assertAlmostEqual(bar(76), 132.41, places=2)
        self.assertAlmostEqual(bar(88), 153.28, places=2)
        self.assertIn("RAINBOW", song.where(bar(song.PEAK) + 0.1))

    def test_beams_land_on_the_grid_or_measured_bass_pickup(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                if any(abs(cue.at - (bar(n) - 0.235)) < 1e-6 for n in song.DROPS):
                    continue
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

    def test_every_send_keeps_a_little_slack(self):
        for cues in (SUNG, OURS):
            for a, b in zip(cues, cues[1:]):
                if b.kind == show.FRAME:
                    self.assertGreaterEqual(b.send_start - a.at, motion.SEND_GAP + 0.05, b.label)


class Moves(unittest.TestCase):
    def test_the_wall_is_never_dark_for_long_except_before_a_drop_and_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.BLACKOUT and "blackout before bar" not in a.label:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)
                if a.kind == show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 2.4, a.label)

    def test_nothing_holds_longer_than_two_bars(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                if a.kind != show.BLACKOUT:
                    self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):           # the projector's own animations move by themselves
                self.assertTrue(motion.moves(cue.scenes) or getattr(cue, "look", "").startswith("prog:"), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_drops_change_at_least_every_bar(self):
        for first, last in DROP_SPANS:
            span = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(span, span[1:]):
                held = 2 if getattr(a, "look", "").startswith("prog:") else 1.15
                self.assertLessEqual(b.at - a.at, held * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")

    def test_loose_ends_whip_and_bundles_come_untied(self):
        """The signature: beam lists that whip like a rope's free end (they swing across the room and ripple), and
        bundles of beams knotted at the floor splaying loose; knots of light (trefoil, torus knot, infinity)."""
        whips = [c for c in SUNG if show.is_program(c) and "LOOSE ENDS" in c.label]
        self.assertGreaterEqual(len(whips), 12)
        for cue in whips:
            self.assertTrue(all(s.channels.get("hmove", 0) >= 128 and s.channels.get("wave", 0) >= 128
                                for s in cue.scenes if s.channels.get("color") is not None), cue.label)
        self.assertGreaterEqual(sum("UNTIED" in c.label for c in SUNG), 5)
        self.assertGreaterEqual(sum("KNOTS" in c.label for c in SUNG), 4)


class Drops(unittest.TestCase):
    def test_every_drop_punches_twice_on_the_bass_pickup(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - (bar(n) - 0.235)) < 1e-6)
                drop, before = cues[i], cues[i - 1]
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertAlmostEqual(drop.at - before.at, 0.96)
                self.assertTrue(show.is_program(drop))
                steps = drop.scenes[1:] + drop.scenes[:1]
                self.assertEqual([s.channels["size"] for s in steps], [0, 60, 0])
                self.assertAlmostEqual(sum(s.seconds for s in steps[:2]), 0.4)
                self.assertGreaterEqual(cues[i + 1].send_start - drop.at, 0.5)

    def test_a_riser_runs_into_every_drop_that_follows_a_beat(self):
        for n in song.DROPS[1:]:                       # drop 1 comes straight out of the sung passage's hook
            risers = [c for c in SUNG if "Riser" in c.label and bar(n - 2.5) <= c.at < bar(n)]
            self.assertEqual(len(risers), 1, f"bar {n}")

    def test_the_knot_comes_back_on_every_drop_and_looser_each_time(self):
        hits = [next(c for c in at(SUNG, n, 3) if c.kind == show.FRAME) for n in song.DROPS]
        for cue in hits:
            self.assertIn("loose_knot", cue.names, cue.label)
            self.assertIn("knot", cue.names, cue.label)                                 # the A-Knot with it
        self.assertEqual(len(colours(hits[-1]) - {art.COLORS["white"]}), 6)           # the whole rainbow, at last
        counts = [re.search(r"in ([a-z-]+) beams", c.label).group(1) for c in hits]
        self.assertEqual(counts, ["twelve", "sixteen", "twenty", "twenty-four"])
        states = [re.search(r"THE KNOT ([A-Z ]+?)[,:]", c.label).group(1) for c in hits[:3]]
        self.assertEqual(states, ["LOOSENING", "A LOOSE LOOP", "UNTIED"])
        self.assertTrue(any("pulled tight" in c.label for c in SUNG if c.at < bar(8)))          # tight at the start
        self.assertTrue(any("DAWN" in c.label and "untied" in c.label for c in SUNG if c.at > bar(96)))  # the answer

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
        self.assertGreaterEqual(len(set(logos)), 6)
        knots = {c.label for c in SUNG if "knot" in (getattr(c, "names", None) or ())}
        self.assertGreaterEqual(len(knots), 10)
        self.assertTrue(any("knot_partial" in c.label for c in SUNG if c.at < bar(8)))          # drawing itself in
        for first, last in DROP_SPANS:                                                           # in every drop
            self.assertTrue(any(bar(first) <= c.at <= bar(last) for c in SUNG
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
        self.assertGreaterEqual(len(lines), 35)

    def test_the_breakdown_is_a_haze_section_with_no_picture(self):
        """Eight bars and more of beams in the haze: few points, long lines, no picture and no word."""
        first, last = song.HAZE_BARS
        self.assertGreaterEqual(last - first, 8)
        section = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(section), 12)
        for cue in section:
            self.assertFalse(getattr(cue, "names", None) or getattr(cue, "text", None), cue.label)
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "haze:")[:5] in ("haze:", "reel:"), cue.label)
                self.assertLessEqual(len(cue.points), 90, cue.label)

    def test_a_haze_sweep_in_a_drop_on_a_seeded_one_in_three(self):
        draws = {n: song.hazy(n) for n in song.DROPS}
        self.assertEqual(draws, {n: song.hazy(n) for n in song.DROPS})
        self.assertTrue(any(draws.values()))
        for (first, last), n in zip(DROP_SPANS, song.DROPS):
            swept = [c for c in SUNG if "haze draw" in c.label and bar(first) <= c.at <= bar(last) + 1]
            self.assertEqual(bool(swept), draws[n], f"bar {n}")

    def test_words_read_one_colour_and_never_doubled(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and getattr(cue, "text", None) and cue.text not in song.CREDITS:
                if "a colour a letter" in cue.label:
                    self.assertGreaterEqual(cue.at, bar(song.PEAK) - 0.01, cue.label)
                    self.assertIn("Futural", cue.label)
                self.assertNotIn("out of register", cue.label)
                self.assertNotIn("seen double", cue.label)
        self.assertEqual(len({p[2] for p in song.word(song.WORD, "gold", 120) if p[2]}), 1)

    def test_the_title_word_never_looks_the_same_twice(self):
        words = [c for c in OURS if getattr(c, "text", None) == song.WORD]
        self.assertEqual(len(words), 6)
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in words}
        self.assertEqual(len(looks), 6)


class Sung(unittest.TestCase):
    def test_the_phrases_take_their_lines_from_the_page(self):
        table, notes = song.slots(PAGE)
        self.assertTrue(notes[0].endswith("not scored as lines here (not shown)"))
        self.assertEqual(TABLE["c0.0"].text, line(16, 7))
        self.assertEqual(TABLE["c1.0"].text, line(16, 7))          # the second pass: the same line
        self.assertEqual(TABLE["c0.3"].text, line(19, 4))
        self.assertEqual(TABLE["s.2"].text, line(20, 5))           # the hook chopped into a drop: the hook's line

    def test_the_real_page_fits_too_if_it_is_here(self):
        if song.LYRICS_FILE.is_file():
            table, notes = song.slots()
            self.assertTrue(all(s.text for s in table))
            self.assertEqual(song.score().missed, [])

    def test_every_phrase_gets_a_picture_while_it_is_sung(self):
        """With the lyrics page and without it: each phrase has a frame of its own that is whole on its onset (the
        hooks before a drop or a build a beat ahead of it), and stays within the phrase."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in song.LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names or c.text for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(onset - 1.25 * BEAT - 0.01 <= c.at <= onset + 0.01 for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 1.25 * BEAT - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 0.6) * BEAT, role)
                    for when, k, how in getattr(cue, "lands", ()):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_placed(self):
        """Pinned, so rework cannot drift them: (beats after the bar line, pictures) for some phrases."""
        def lands(role, cues=SUNG):
            return [(round((c.at - song.BAR0) / BEAT % 4, 2), tuple(c.names)) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("c0.0")[0], (3.5, ("people", "stranger")))
        self.assertEqual(lands("c0.3")[0], (2.75, ("sunglasses", "teardrop")))
        self.assertEqual(lands("c1.2")[0], (1.75, ("storm_cloud",)))
        self.assertEqual(lands("s.2"), [(1.25, ("balloon",))])

    def test_words_come_from_the_page_and_our_own(self):
        own = {song.WORD, song.CREDIT_TITLE, *song.CREDITS}
        texts = {c.text for c in OURS if getattr(c, "text", None)}
        self.assertEqual(texts, own)
        sung = {c.text for c in SUNG if getattr(c, "text", None)} - own
        self.assertGreaterEqual(len(sung), 6)
        words = {w.upper() for w in " ".join(NATO).split()}
        self.assertTrue(sung <= words, sung)

    def test_blocked_words_are_refused(self):
        self.assertEqual(song.clean("party!"), "PARTY")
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

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:54.7", report)                 # the hook chopped into drop 1, beat 1.25 of bar 31
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(16, 7), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_the_artist_is_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.1 * BAR, cue.text)
                self.assertEqual(cue.cnf[6:11], [0] * 5, cue.text)          # no spin, flip or scroll: it reads
            title = [c for c in cues if getattr(c, "text", None) == song.CREDIT_TITLE][-1]
            self.assertGreater(title.at, credits[-1].at)
            self.assertGreaterEqual(cues[cues.index(title) + 1].at - title.at, 1.5 * BAR)
            self.assertGreaterEqual(sum(1 for p in title.points if p[2]), 60, title.label)

    def test_words_do_not_spin(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and getattr(cue, "text", None):
                self.assertTrue(all(v < 128 for v in cue.cnf[6:9]), cue.label)


if __name__ == "__main__":
    unittest.main()
