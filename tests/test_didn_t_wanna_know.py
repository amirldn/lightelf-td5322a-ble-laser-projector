"""The Didn't Wanna Know show (shows/tracks/didn_t_wanna_know.py): it must fit the projector, stay on the song's measured
grid (84.002 BPM, bar one at 0.155 s), never sit still, put ONE whole frame on the wall for every moment that has to be
seen (nothing timed by waits inside a frame, no size pulse on a frame that is gone within a bar and a half), give every
sung line a picture on its first syllable, bring the motif (the phone) back every time, keep the rainbow for the last
hook, keep blocked words off the wall, open on beams in the haze, and thank the artists. The lyric tests use neutral
placeholder text shaped like the pasted lyrics page (no section headers, fifty-two lines): the song's words are not in
this repo."""

import hashlib
import random
import re
import unittest
from unittest.mock import patch

from lightelf import art, show
from shows import icons, library, motion, songs
from shows.tracks import didn_t_wanna_know as song

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()


def line(n: int, words: int = 14) -> str:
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


def lead_dark(cue: show.Cue) -> float:
    """Seconds a frame is dark before its first lit point (its blanked lead)."""
    return next(i for i, p in enumerate(cue.points) if p[2]) / motion.WIRE


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 80)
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
        self.assertLessEqual(SUNG[-1].at, bar(48))
        self.assertLess(bar(48), song.DURATION)

    def test_the_module_keeps_the_song_contract_and_is_the_songs_show(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(song, name), name)
        self.assertEqual((song.TITLE, song.ARTIST), ("Didn't Wanna Know", "Luke Gomm, LZee"))
        self.assertEqual(songs.BESPOKE["didn-t-wanna-know"], "shows.tracks.didn_t_wanna_know")

    def test_its_pictures_are_in_the_shared_kit(self):
        for name in ("road", "handshake", "boxing_ring", "jacket", "snowflake", "ear"):
            self.assertIn(name, icons.ICONS)
            self.assertIn(name, icons.FACTS)
            for k in range(icons.ICONS[name].steps):
                self.assertLessEqual(icons.cost(name, k), 50, name)
                self.assertLessEqual(art.frame_bounds(icons.icon(name, k, size=300)), 340, name)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """84.002 BPM (the analyser's 168 is double time); the beat comes in on bar 4, the bass is out for bars 11,
        19, 27 and 35."""
        self.assertAlmostEqual(song.BPM, 84.002)
        self.assertAlmostEqual(bar(0), 0.155, places=3)
        self.assertAlmostEqual(bar(4), 11.58, places=2)          # the beat comes in: hook 1
        self.assertAlmostEqual(bar(11), 31.58, places=2)         # the bass out
        self.assertAlmostEqual(bar(19), 54.44, places=2)
        self.assertAlmostEqual(bar(36), 103.01, places=2)        # hook 3
        self.assertIn("RAINBOW", song.where(bar(36) + 0.1))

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
        for cue in SUNG:
            if cue.slack is not None:
                self.assertGreaterEqual(cue.slack, 0.1, cue.label)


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
                self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue) and not getattr(cue, "look", "").startswith("prog:"):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_in_the_hooks_and_verses_every_picture_turns_and_every_word_sways(self):
        for cues in (SUNG, OURS):
            for cue in cues:
                b = (cue.at - song.BAR0) / BAR
                if cue.kind == show.FRAME and any(first <= b < last for first, last, _ in song.LIVELY):
                    if getattr(cue, "text", None):
                        self.assertGreaterEqual(cue.cnf[11], 150, cue.label)
                    else:
                        self.assertTrue(any(v >= 128 for v in cue.cnf[6:11]), cue.label)

    def test_the_hooks_change_at_least_every_bar(self):
        """Outside the projector's own animations (which play by themselves, a big moment of their own)."""
        for first in song.DROPS:
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(first + 8) + 0.01]
            for a, b in zip(ats, ats[1:]):
                if any(abs(c.at - a) < 1e-6 for c in BUILTIN):
                    continue
                self.assertLessEqual(b - a, BAR + 0.01, f"bars {first}-{first + 8} at {a:.1f}s")


class Drops(unittest.TestCase):
    def test_the_wall_goes_dark_before_the_downbeats_the_music_drops_into(self):
        for n in song.VERSES:
            i = next(i for i, c in enumerate(SUNG) if abs(c.at - bar(n)) < 1e-6)
            drop, before = SUNG[i], SUNG[i - 1]
            self.assertEqual(drop.kind, show.FRAME, f"bar {n}")
            if before.kind == show.BLACKOUT:
                dark = song.VERSE_BLACKOUT
                self.assertGreaterEqual(drop.at - drop.seconds - before.at, dark - 0.05, f"bar {n}")
            else:
                self.assertGreaterEqual(lead_dark(drop), 0.3, f"bar {n}")

    def test_dial_on_the_bass_then_the_original_vocal_answer(self):
        for cues in (OURS, SUNG):
            for n, t in zip(song.DROPS, (11.583, 57.296, 103.010), strict=True):
                i = next(i for i, c in enumerate(cues) if abs(c.at - t) < .005)
                dark, hit, answer, sprint = cues[i - 1:i + 3]
                self.assertEqual(dark.kind, show.BLACKOUT)
                self.assertGreaterEqual(hit.at - dark.at, 1.2)
                self.assertTrue(show.is_program(hit))
                self.assertEqual(len(hit.commands), 2)
                self.assertGreaterEqual(hit.slack, .1)
                self.assertGreaterEqual(len(hit.scenes), 8 if n == song.PEAK else 5)
                self.assertEqual(hit.scenes[1].group, "arcs")
                self.assertGreaterEqual(answer.send_start - hit.at, .45)
                self.assertAlmostEqual(answer.at, bar(n, 1.75))
                self.assertAlmostEqual(sprint.at, bar(n, 3))
                self.assertIn("knot" if n == 4 else "runner", sprint.names)

    def test_a_riser_climbs_into_every_hook(self):
        for n in song.DROPS:
            risers = [c for c in SUNG if show.is_program(c) and bar(n - 2) < c.at < bar(n) and "Riser" in c.label]
            self.assertTrue(risers, f"bar {n}")

    def test_the_motif_comes_back_every_time_and_peaks_in_the_rainbow(self):
        phone = lambda c: c.kind == show.FRAME and {"smartphone", "telephone"} & set(getattr(c, "names", ()))
        hits = [next(c for c in SUNG if phone(c) and bar(n) - 0.01 <= c.at < bar(n + 1)) for n in song.MOTIF]
        looks = [(tuple(sorted(colours(c))), len(c.points) // 8, c.label) for c in hits]
        self.assertEqual(len(set(looks)), len(looks))
        ringing = [hits[song.MOTIF.index(n)] for n in (9, 25, 41)]             # ringing, bigger each time
        self.assertLess(len(ringing[0].points), len(ringing[2].points))
        self.assertEqual(len(colours(ringing[2])), 6)

    def test_the_runner_becomes_a_horse_then_a_stampede(self):
        names = lambda n: {x for c in SUNG if bar(n) - 0.01 <= c.at < bar(n + 2) for x in getattr(c, "names", ())}
        self.assertIn("runner", names(6))
        self.assertIn("horse", names(22))
        self.assertIn("stampede", names(38))

    def test_the_rainbow_waits_for_the_last_hook(self):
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
            self.assertGreaterEqual(sum(len(colours(c)) >= 4 for c in frames if c.at >= peak), 6)


class Sung(unittest.TestCase):
    def test_the_page_is_dealt_by_its_place(self):
        table, notes = song.slots(PAGE)
        for role in LINES:
            self.assertEqual(TABLE[role].text, line(song.PAGE[role]), role)
        self.assertEqual(TABLE["c0"].text, TABLE["e0"].text)                        # the three hooks are one recording
        self.assertEqual(len(notes), song.PAGE_LINES - len(set(song.PAGE.values())))  # the third verse is not in this edit

    def test_default_uses_only_pinned_words_for_this_recording(self):
        self.assertEqual(song.LYRICS_FILE.name, "didn-t-wanna-know-captions.txt")
        with patch.object(song, "lyrics_source", return_value="wrong page\nbar 14.125: SKY"):
            self.assertEqual([(s.role, s.text) for s in song.slots()[0] if s.text], [("a3", "SKY")])
            self.assertIn(("a3", "SKY"), [(getattr(c, "role", None), getattr(c, "text", None)) for c in song.cues()])
            self.assertEqual(song.slots(), song.slots(song.lyrics_source()))
        with patch.object(song, "WRONG_PAGE", hashlib.sha256(b"wrong page").hexdigest()):
            with self.assertRaisesRegex(ValueError, "different recording"):
                song.cues("Wrong   PAGE")
        with patch.object(song, "lyrics_source", return_value=""):
            self.assertEqual([c.at for c in song.cues()], [c.at for c in song.cues("")])
        self.assertEqual(song.score().missed, [])

    def test_every_sung_line_gets_a_picture_on_its_first_syllable(self):
        """With the lyrics page and without it: every line has a cue of its own on the line's measured onset (a
        frame whole then, or the projector's own animation starting then), and every frame of the line is whole
        while it is sung (plus a little), one part, on its moment."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in song.slots("")[0]})):
            for role in LINES:
                slot, mine = table[role], [c for c in cues if getattr(c, "role", None) == role]
                self.assertTrue(mine, role)
                self.assertTrue(any(c.names for c in mine), role)
                onset = bar(slot.bar)
                self.assertTrue(any(abs(c.at - onset) < 0.01 and (c.names or getattr(c, "text", None)) for c in mine), role)
                for cue in mine:
                    self.assertGreaterEqual(cue.at, onset - 0.01, role)
                    self.assertLessEqual(cue.at, onset + (slot.beats + 2) * BEAT, role)
                    for when, k, how in cue.lands:
                        self.assertEqual(how, "whole", role)
                        self.assertAlmostEqual(cue.at - (len(cue.points) - 1 - k) / motion.WIRE, when, delta=0.01, msg=role)

    def test_the_pictures_are_where_the_words_were_measured(self):
        """Pinned, so rework cannot drift them: (bar, beat) of the first picture of some lines."""
        def first(role):
            c = next(c for c in SUNG if getattr(c, "role", None) == role)
            b = (c.at - song.BAR0) / BAR
            return int(round(b, 4)), round(b % 1 * 4, 2) % 4, c.names
        self.assertEqual(first("h0"), (4, 0.0, ("dial",)))
        self.assertEqual(first("h3"), (8, 0.0, ("smartphone",)))
        self.assertEqual(first("a1"), (12, 2.0, ("eye",)))
        self.assertEqual(first("a4"), (14, 3.75, ("ear",)))
        self.assertEqual(first("a5"), (16, 0.0, ("handshake",)))
        self.assertEqual(first("c2"), (22, 0.0, ("horse",)))              # the projector's own horse, galloping
        self.assertEqual(first("b4"), (30, 2.25, ("boxing_ring",)))
        self.assertEqual(first("b8"), (33, 1.75, ("jacket",)))
        self.assertEqual(first("e2"), (38, 0.0, ("stampede",)))
        self.assertEqual(first("e5"), (42, 0.0, ("eagle",)))

    def test_the_title_word_never_looks_the_same_twice(self):
        for cues in (SUNG, OURS):
            words = [c for c in cues if getattr(c, "text", None) == song.WORD]
            self.assertEqual(len(words), 4)
            self.assertEqual(len({c.label.split("' ", 1)[1] for c in words}), 4)
            self.assertEqual(len({(tuple(c.cnf), tuple(sorted(colours(c)))) for c in words}), 4)

    def test_words_that_should_not_be_shown_stay_off_the_wall(self):
        """A blocked word never goes up; its moment gets the line's picture instead."""
        target = song.key_word(TABLE["a1"].text, 0)
        shown = [c.text for c in SUNG if getattr(c, "text", None) and getattr(c, "role", None)]
        self.assertIn(target, shown)
        blocked = set(song.BLOCKED)
        song.BLOCKED.add(hashlib.md5(target.lower().encode()).hexdigest()[:8])
        try:
            self.assertIsNone(song.clean(target))
            cues = song.cues(lyrics=PAGE)
            self.assertNotIn(target, [c.text for c in cues if getattr(c, "text", None)])
            self.assertTrue(any("eye" in c.names for c in cues if getattr(c, "role", None) == "a1" and c.at > bar(13)))
        finally:
            song.BLOCKED.clear()
            song.BLOCKED.update(blocked)

    def test_the_fight_lines_get_pictures_and_no_words(self):
        for role in ("b6", "b7"):
            mine = [c for c in SUNG if getattr(c, "role", None) == role]
            self.assertTrue(mine)
            self.assertFalse(any(getattr(c, "text", None) for c in mine), role)

    def test_only_single_words_of_the_page_go_up(self):
        mine = [c for c in SUNG if getattr(c, "text", None) and c.text not in song.OWN_WORDS + song.CREDITS]
        self.assertGreaterEqual(len(mine), 8)
        for cue in mine:
            self.assertRegex(cue.text, r"^[A-Z0-9]+$")

    def test_pictures_outnumber_frames_of_words_alone(self):
        frames = [c for c in SUNG if c.kind == show.FRAME]
        pictures = [c for c in frames if getattr(c, "names", ())]
        words = [c for c in frames if getattr(c, "text", None) and not getattr(c, "names", ())]
        self.assertGreaterEqual(len(pictures), 40)
        self.assertGreater(len(pictures), 2 * len(words))

    def test_the_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in NATO:
                self.assertNotRegex(cue.label.lower(), rf"\b{private}\b", cue.label)

    def test_the_report_places_every_phrase_without_its_words(self):
        report = song.slot_report(PAGE, words=False)
        self.assertIn("0:11.6", report)                 # the hook's first line, bar 4
        for word in NATO:
            self.assertNotIn(word, report.lower())
        self.assertIn(line(8), song.slot_report(PAGE))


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

    def test_the_artists_are_thanked_then_the_title_then_the_phone_before_the_final_blackout(self):
        for cues in (OURS, SUNG):
            credits = [c for c in cues if getattr(c, "text", None) in song.CREDITS + (song.CREDIT_TITLE,)]
            self.assertEqual([c.text for c in credits], list(song.CREDITS) + [song.CREDIT_TITLE])
            for cue in credits:
                after = cues[cues.index(cue) + 1]
                self.assertGreaterEqual(after.send_start - cue.at, 1.6, cue.text)        # whole for 1.6 s, after it draws in
                self.assertGreaterEqual(len(cue.points), 60, cue.text)
                self.assertGreaterEqual(cue.cnf[11], 200, cue.text)                   # swaying (no pulse: each lives a bar)
            self.assertIn("telephone", cues[-2].names)                                  # the phone, picked up, at the very end
            self.assertIn("knot", cues[-2].names)

    def test_words_are_one_colour_on_a_road_sign(self):
        """Every lyric word (and the title word) is one colour on a plate: the plate's first stroke is a closed
        rectangle round it."""
        for cue in SUNG:
            text = getattr(cue, "text", None)
            if text and text not in song.CREDITS + (song.CREDIT_TITLE,):
                lit = [p for p in cue.points if p[2]]
                box = cue.points[:5]
                self.assertEqual(box[0][:2], box[4][:2], cue.label)
                self.assertEqual({p[0] for p in box[1:]} | {p[1] for p in box[1:]} != set(), True)
                if not getattr(cue, "names", ()) and "beams" not in cue.label and "rays" not in cue.label:
                    self.assertLessEqual(len({p[2] for p in lit}), 2, cue.label)          # the word's colour and the plate's

    def test_fonts_and_colours_keep_changing(self):
        looks = {tuple(sorted(colours(c))) for c in SUNG if getattr(c, "text", None)}
        self.assertGreaterEqual(len(looks), 6)


class Variety(unittest.TestCase):
    """The user's standing ask: every song feels different. Library looks are tagged with their id (`look`)."""
    looks = [getattr(c, "look", None) for c in SUNG if getattr(c, "look", None)]

    def test_the_a_knot_comes_in_many_forms(self):
        knots = {i for i in self.looks if i.startswith("logo:")}
        self.assertGreaterEqual(len(knots), 4)
        self.assertEqual(len(knots), len([i for i in self.looks if i.startswith("logo:")]))      # never the same one twice
        drawn_in = [c for c in SUNG if "draws itself in" in c.label or "drawing itself in" in c.label]   # brand.knot_partial
        self.assertGreaterEqual(len(drawn_in), 2)

    def test_the_projectors_own_animations_are_big_moments(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.startswith("prog:")}), 2)
        for cue in BUILTIN:
            nxt = SUNG[SUNG.index(cue) + 1]
            self.assertGreaterEqual(nxt.at - cue.at, 2 * BAR - 0.01, cue.label)                 # two bars or more each

    def test_a_wide_range_of_line_looks(self):
        self.assertGreaterEqual(len({i for i in self.looks if i.split(":")[0] in ("geo", "seq", "haze", "reel")}), 8)

    def test_nothing_reserved_for_other_shows(self):
        for i in self.looks:
            self.assertNotIn("reserved", library.get(i).base, i)

    def test_the_intro_is_beams_in_the_haze(self):
        """The intro has no picture on the wall: only haze and reel looks and beam lists."""
        first, last = song.HAZE_BARS
        cues = [c for c in SUNG if bar(first) - 0.01 <= c.at < bar(last) - 0.01]
        self.assertGreaterEqual(len(cues), 6)
        for cue in cues:
            if cue.kind == show.FRAME:
                self.assertTrue(getattr(cue, "look", "").split(":")[0] in ("haze", "reel"), cue.label)
                self.assertFalse(getattr(cue, "text", None) or getattr(cue, "names", ()), cue.label)

    def test_every_bar_with_the_bass_gone_has_beams_in_the_air(self):
        for n in (11, 19, 27, 35):
            near = [getattr(c, "look", "") or "" for c in SUNG if bar(n - 1, 2) <= c.at < bar(n + 1)]
            self.assertTrue(any(i.startswith(("haze:", "logo:")) for i in near), n)

    def test_each_hook_draws_its_haze_sweep_reproducibly(self):
        for n in song.DROPS:
            self.assertEqual(song.HAZE_SWEEPS[n], random.Random(f"didn-t-wanna-know:{n}").random() < 1 / 3)
            sweeps = [c for c in SUNG if "haze sweep" in c.label and bar(n) <= c.at < bar(n + 8)]
            self.assertEqual(bool(sweeps), song.HAZE_SWEEPS[n], n)


if __name__ == "__main__":
    unittest.main()
