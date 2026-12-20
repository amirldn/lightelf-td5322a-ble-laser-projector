"""The Break Ya Neck show (shows/tracks/break_ya_neck.py): it must fit the projector, stay on the song's measured grid,
never sit still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside
a frame, no size pulse on a frame that is gone within a bar and a half), give the sung lines pictures on their words,
read which hook line is which from its words, bring the record back on every drop and bigger each time, keep the
rainbow for the last drop, keep blocked words off the wall, and thank the artists, then the title. The lyric tests
use neutral placeholder text shaped like the pasted lyrics page (no section headers; asides in brackets; one block
of lines that are nothing but asides): the song's words are not in this repo."""

import hashlib
import re
import unittest

from lightelf import art, show
from shows import icons, motion
from shows.tracks import break_ya_neck as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()
HOOK_ENDS = ("lima", "mike", "oscar", "papa")        # placeholder last words, standing in for the hook's four


def line(n: int, words: int = 4) -> str:
    """Placeholder line n: `words` words, each line starting and ending on its own pair."""
    return " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()


def page() -> str:
    """A page shaped like the real one: 66 sung lines, seventeen asides (eight of them lines of their own)."""
    rows = [line(n) for n in range(66)]
    for n in (11, 20, 24, 36, 40, 44, 60, 64):
        rows[n] += " (Hup)"
    rows[41:41] = [f"({NATO[k].capitalize()} {NATO[k + 9]})" for k in range(8)]
    rows.append("(Hup)")
    return "\n".join(["# a pasted page", ""] + rows)


PAGE = page()
OURS = song.cues(lyrics="")              # the show with no lyrics file
SUNG = song.cues(lyrics=PAGE)            # the show with a page of lines
TABLE = {s.role: s for s in song.slots(PAGE)[0]}
LINES = ([f"a{k}" for k in range(16)] + ["call"] + [f"b{k}" for k in range(8)] + [f"c{k}" for k in (0, 2, 3, 4, 6, 7)] +
         [f"{p}{k}" for p in "dfgh" for k in range(8) if f"{p}{k}" not in ("f7", "h6", "h7")])
bar, BAR, BEAT = song.bar, song.BAR, song.BEAT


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
            self.assertGreater(len(cues), 130)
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
        self.assertEqual((song.TITLE, song.ARTIST), ("Break Ya Neck", "MPH, IRAH"))

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("record", "decks", "head_nod", "footsteps", "headphones", "warning"):
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 60, name)

    def test_the_lyrics_page_is_found_where_the_songs_live(self):
        self.assertEqual(song.LYRICS_FILE.parent.name, "music")
        self.assertTrue((song.LYRICS_FILE.parent.parent / "shows" / "tracks" / "break_ya_neck.py").is_file())


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """134.999 BPM from 0.025 s; the sub bass comes in on these bar lines."""
        self.assertAlmostEqual(song.BPM, 134.999)
        self.assertAlmostEqual(bar(0), 0.025, places=3)
        self.assertAlmostEqual(bar(24), 42.69, places=2)        # drop 1
        self.assertAlmostEqual(bar(42), 74.69, places=2)        # drop 2
        self.assertAlmostEqual(bar(72), 128.03, places=2)       # drop 3
        self.assertAlmostEqual(bar(88), 156.47, places=2)       # the last drop
        self.assertIn("RAINBOW", song.where(bar(88) + 0.1))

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

    def test_every_send_keeps_a_little_slack(self):
        for cues in (SUNG, OURS):
            for a, b in zip(cues, cues[1:]):
                if b.kind == show.FRAME:
                    self.assertGreaterEqual(b.send_start - a.at, motion.SEND_GAP + 0.05, b.label)


class Moves(unittest.TestCase):
    def test_the_wall_is_never_dark_for_long_except_before_a_drop_and_at_the_end(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:-1]):
                if a.kind == show.BLACKOUT and "blackout before bar" not in a.label:
                    self.assertLessEqual(b.at - a.at, 1.8, a.label)
                if a.kind == show.BLACKOUT:                              # the pre-drop dark: a beat or so
                    self.assertLessEqual(b.at - a.at, 2.2, a.label)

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
        for first, last in ((24, 39), (42, 55), (72, 87), (88, 97)):
            span = [c for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last) + 0.01]
            for a, b in zip(span, span[1:]):
                held = 2 if getattr(a, "look", "").startswith("prog:") or "Riser" in a.label else 1    # its own changes inside
                self.assertLessEqual(b.at - a.at, held * BAR + 0.01, f"bars {first}-{last} at {a.at:.1f}s")

    def test_the_rewind_spins_backwards(self):
        """The signature: the record on the select line and the drop-3 record turn anticlockwise (192-255)."""
        rewinds = [c for c in OURS if c.kind == show.FRAME and "BACKWARDS" in c.label and "record" in (c.names or ())]
        self.assertGreaterEqual(len(rewinds), 8)
        for cue in rewinds:
            self.assertGreaterEqual(cue.cnf[6], 192, cue.label)
        self.assertGreaterEqual(at(OURS, 72, 6.5)[-1].cnf[6], 192)


class Drops(unittest.TestCase):
    def test_every_drop_lands_out_of_the_dark(self):
        for cues in (SUNG, OURS):
            for n in song.DROPS:
                i = next(i for i, c in enumerate(cues) if abs(c.at - bar(n)) < 1e-6)
                drop, before = cues[i], cues[i - 1]
                self.assertEqual(before.kind, show.BLACKOUT)
                self.assertAlmostEqual(drop.at - before.at, 1.05)
                self.assertTrue(show.is_program(drop))
                self.assertEqual(len(drop.scenes), 4)
                self.assertEqual(drop.scenes[1].channels["rotate"], 175)
                self.assertGreaterEqual(cues[i + 1].send_start - drop.at, 0.35)

    def test_a_riser_runs_into_every_drop(self):
        for n in song.DROPS:
            risers = [c for c in SUNG if "Riser" in c.label and bar(n - 3.5) <= c.at < bar(n)]
            self.assertEqual(len(risers), 1, f"bar {n}")

    def test_the_record_comes_back_on_every_drop_and_bigger_each_time(self):
        hits = [next(c for c in at(SUNG, n, beat) if c.kind == show.FRAME)
                for n, beat in zip(song.DROPS, (6, 2.75, 6.5, 3.5))]
        for cue in hits:
            self.assertIn("record", cue.names, cue.label)
        self.assertEqual(len(colours(hits[-1]) - {art.COLORS["white"]}), 6)           # the whole rainbow, at last
        self.assertIn("knot", hits[-1].names)                                          # the A-Knot for its label
        self.assertLessEqual(max(len(colours(c)) for c in hits[:3]), 3)
        sizes = [sum(1 for p in c.points if p[2]) for c in hits]
        self.assertGreater(sizes[1], sizes[0])
        self.assertGreater(sizes[3], sizes[0])
        self.assertIn("record", at(SUNG, 2)[0].names)                                  # the record starts in the intro
        self.assertIn("knot", at(SUNG, 2)[0].names)
        self.assertTrue(any("arm lifts off" in c.label for c in SUNG if bar(94) < c.at < bar(98)))   # and stops at the end

    def test_the_rainbow_waits_for_the_last_drop(self):
        peak = bar(song.PEAK) - 0.01
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        many = lambda c: len({s.channels.get("color") for s in c.scenes} - {None}) >= 4
        for cues in (SUNG, OURS):
            lists = [c for c in cues if show.is_program(c) and "Riser" not in c.label]
            self.assertFalse([c.label for c in lists if c.at < peak and (flowing(c) or many(c))])
            self.assertGreaterEqual(sum(flowing(c) or many(c) for c in lists if c.at >= peak), 3)
            frames = [c for c in cues if c.kind == show.FRAME]
            for c in frames:
                if c.at < peak:
                    self.assertLessEqual(len(colours(c)), 3, c.label)
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)


class Variety(unittest.TestCase):
    """The user's standing ask: every song its own, the A-Knot in many forms, the projector's own animations, a
    wide range of line looks, haze, and words that read."""

    def looks(self, prefix, cues=SUNG):
        return [c.look for c in cues if getattr(c, "look", "").startswith(prefix)]

    def test_the_a_knot_comes_in_four_forms_or_more_never_the_same_twice(self):
        logos = self.looks("logo:")
        self.assertEqual(len(logos), len(set(logos)))
        self.assertGreaterEqual(len(set(logos)), 4)
        knots = {c.label for c in SUNG if "knot" in (getattr(c, "names", None) or ())}
        self.assertGreaterEqual(len(knots), 6)
        self.assertTrue(any("knot_partial" in c.label for c in SUNG if c.at < bar(4)))          # drawing itself in
        for n in (24, 42, 72, 88):                                                               # in every drop
            self.assertTrue(any(bar(n) <= c.at < bar(n + 16) for c in SUNG if getattr(c, "look", "") in logos or "knot" in (getattr(c, "names", None) or ())), n)

    def test_two_of_the_projectors_own_animations_are_big_moments(self):
        progs = self.looks("prog:animation")
        self.assertGreaterEqual(len(set(progs)), 2)
        for cue in (c for c in SUNG if getattr(c, "look", "").startswith("prog:")):
            nxt = min(c.at for c in SUNG if c.at > cue.at + 1e-6)
            self.assertGreaterEqual(nxt - cue.at, 2 * BAR - 0.01, cue.label)            # two bars each

    def test_a_wide_range_of_line_looks_from_the_library(self):
        lines = {lk for p in ("geo:", "seq:", "haze:", "reel:") for lk in self.looks(p)}
        self.assertGreaterEqual(len(lines), 25)

    def test_the_breakdown_is_a_haze_section_with_no_picture(self):
        """Eight bars of beams in the haze: few points, long lines, no picture and no word."""
        first, last = song.HAZE_BARS
        section = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01 and c.kind != show.BLACKOUT]
        self.assertGreaterEqual(len(section), 7)
        for cue in section:
            self.assertFalse(getattr(cue, "names", None) or getattr(cue, "text", None), cue.label)
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "haze:").startswith("haze:"), cue.label)    # a drawn fan or star of beams has no id
                self.assertLessEqual(len(cue.points), 60, cue.label)

    def test_a_haze_sweep_in_a_drop_on_a_seeded_one_in_three(self):
        draws = {n: song.hazy(n) for n in song.DROPS}
        self.assertEqual(draws, {n: song.hazy(n) for n in song.DROPS})                  # the same every build
        self.assertTrue(any(draws.values()))
        for n, hazy in draws.items():
            swept = [c for c in SUNG if getattr(c, "look", "") in ("haze:beam_sweep", "haze:light_sheet_sweep")
                     and bar(n) <= c.at < bar(n + 14) and "haze draw" in c.label]
            self.assertEqual(bool(swept), hazy, f"bar {n}")

    def test_words_read_one_colour_in_cursive_and_never_doubled(self):
        for cue in SUNG:
            if cue.kind == show.FRAME and getattr(cue, "text", None):
                if "Cursive" in cue.label:
                    self.assertNotIn("a colour a letter", cue.label)
                self.assertNotIn("out of register", cue.label)
                self.assertNotIn("seen double", cue.label)
        for k in range(4):
            pts, _, how = song.the_word(k, 140)
            self.assertNotIn("a colour a letter", how)
        self.assertEqual(len({p[2] for p in song.word(song.WORD, "violet", 90) if p[2]}), 1)


class Sung(unittest.TestCase):
    def test_every_line_of_the_page_has_a_phrase(self):
        table, notes = song.slots(PAGE)
        self.assertEqual(notes, [])
        self.assertEqual(len([s for s in table if s.kind == "line"]), 66)
        self.assertEqual(TABLE["a0"].text, line(0))
        self.assertEqual(TABLE["call"].text, line(16))
        self.assertEqual(TABLE["b0"].text, line(17))
        self.assertEqual(TABLE["c0"].text, line(25))
        self.assertEqual(TABLE["d0"].text, line(33))
        self.assertEqual(TABLE["f0"].text, line(41))
        self.assertEqual(TABLE["g0"].text, line(49))
        self.assertEqual(TABLE["h7"].text, line(64))
        self.assertEqual(TABLE["last"].text, line(65))
        self.assertEqual(TABLE["e0"].text, "Alpha kilo")
        self.assertEqual(TABLE["x8"].text, "Hup")

    def test_the_real_page_fits_too_if_it_is_here(self):
        if song.LYRICS_FILE.is_file():
            self.assertEqual(song.slots()[1], [])
            self.assertEqual(song.score().missed, [])
            self.assertEqual(len([s for s in song.slots()[0] if s.text]), 66 + 17)

    def test_the_sung_lines_get_a_picture_while_they_are_sung(self):
        """With the lyrics page and without it: each line has a frame of its own that is whole between the line's
        onset and its end (plus a little), and every such frame is one part, whole on its moment. The chant's
        a cappella second line has the riser; its fifth and sixth the projector's dancer; the last line of the
        rebuild and of drop 3 the riser."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names or c.text for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(onset - 0.01 <= c.at <= onset + (slot.beats + 0.6) * BEAT for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    for when, k, how in getattr(cue, "lands", ()):
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_placed(self):
        """Pinned, so rework cannot drift them: (beats after the bar line, pictures) for some lines."""
        def lands(role, cues=SUNG):
            return [(round((c.at - song.BAR0) / BEAT % 4, 2), c.names) for c in cues if getattr(c, "role", None) == role]
        self.assertEqual(lands("a0", OURS), [(3.0, ("head_nod",))])
        self.assertEqual(lands("a1", OURS), [(3.0, ("record",))])
        self.assertEqual(lands("b0", OURS)[0], (0.0, ("scratch",)))
        self.assertEqual(lands("c2", OURS), [(0.0, ("scratch",)), (2.75, ("record",))])
        self.assertEqual(lands("g0", OURS), [(0.0, ("scratch",)), (2.0, ("warning",))])
        self.assertEqual(lands("g7", OURS), [(0.0, ("record",))])
        self.assertEqual(lands("d2", OURS), [(0.0, ("knot",))])

    def test_the_hook_picture_follows_the_words_not_the_place(self):
        """Which of the hook's four lines a line is comes from its last word (hashed): a page whose neck line sits
        where the decks line was expected still gets the nodding head."""
        hashes = {v: k for k, v in song.HOOK_KEYS.items()}
        self.assertEqual(hashlib.md5(b"neck").hexdigest()[:8], hashes[song.NECK])
        self.assertEqual(song.hook_kind("a2", "Any old words then neck"), song.NECK)
        self.assertEqual(song.hook_kind("a0", "Any old words then deck"), song.DECKS)
        self.assertEqual(song.hook_kind("a3", ""), song.STEP)                  # no words: its place in the block
        self.assertIsNone(song.hook_kind("a3", "Something else entirely"))    # the page has something else here
        self.assertIsNone(song.hook_kind("g1", None))                         # the verse is not the hook

    def test_the_neck_word_never_looks_the_same_twice(self):
        words = [c for c in OURS if getattr(c, "text", None) == song.WORD]
        self.assertEqual(len(words), 5)
        looks = {(tuple(c.cnf), tuple(sorted(colours(c))), len(c.points)) for c in words}
        self.assertEqual(len(looks), 5)

    def test_the_hook_pictures_move_on_each_pass(self):
        """The same hook line never shows the same picture step twice running."""
        for name in ("head_nod", "record", "decks", "footsteps"):
            frames = [c for c in OURS if c.kind == show.FRAME and getattr(c, "role", "") and c.names == (name,) and "line:" in c.label]
            self.assertGreaterEqual(len(frames), 5, name)
            for a, b in zip(frames, frames[1:]):
                self.assertNotEqual((str(a.points), tuple(a.cnf)), (str(b.points), tuple(b.cnf)), a.label)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        target = song.key_word(TABLE["g5"].text)
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("bolt" in c.names for c in cues if getattr(c, "role", None) == "g5"))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)
        self.assertIsNone(song.clean("kill"))

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 1)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 70)
        self.assertGreater(len(pictures), 5 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO + ["hup"]:
                self.assertNotIn(private, cue.label.lower(), cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:06.7", report)                 # the first line, beat 4 of bar 3
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(0), song.slot_report(PAGE))


class Words(unittest.TestCase):
    def test_without_the_lyrics_only_our_own_words_go_on_the_wall(self):
        ok = set(" ".join(song.OWN_WORDS).split())
        for text in song.CREDITS:
            ok |= set(re.findall(r"[A-Z0-9&.$]+", text))
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreaterEqual(len(texts), 6)
        for text in texts:
            for word in re.findall(r"[A-Z0-9&.$]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_artists_are_thanked_then_the_title_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS]
            self.assertEqual([c.text for c in credits], list(song.CREDITS))
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.at - cue.at, 1.1 * BAR, cue.text)
                self.assertEqual(cue.cnf[6:10], [0] * 4, cue.text)          # no spin, flip or sideways scroll: it reads
            title = cues[-2]
            self.assertEqual(title.text, song.TITLE_WORDS)
            self.assertGreater(title.at, credits[-1].at)
            self.assertGreaterEqual(cues[-1].at - title.at, 1.5 * BAR)
            self.assertGreaterEqual(sum(1 for p in title.points if p[2]), 60, title.label)

    def test_words_roll_slowly_enough_never_to_wrap(self):
        """The vertical scroll (cnf 10) wraps at the edge of the wall: no word may travel far enough to be caught
        half at the top and half at the bottom (the renderer's scroll: 140 units a second per unit of speed)."""
        rolled = 0
        for cue, nxt in zip(SUNG, SUNG[1:]):
            if cue.kind == show.FRAME and getattr(cue, "text", None) and cue.cnf and cue.cnf[10] >= 128:
                rolled += 1
                travel = 140 * (0.6 + 7.0 * (cue.cnf[10] - 128) / 127) * (nxt.at - cue.at)
                if cue.text in song.CREDITS + (song.TITLE_WORDS,):   # the credits and the title: the name never wraps
                    name = [p[1] for p in cue.points if p[2] and p[1] < -40]       # (drawn low, the badge above it)
                    self.assertLess(max(name) + travel, 400, cue.label)
                else:                                                 # a word drawn at or below the middle stays on
                    self.assertLess(travel, 270, cue.label)
        self.assertGreaterEqual(rolled, 7)

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


if __name__ == "__main__":
    unittest.main()
