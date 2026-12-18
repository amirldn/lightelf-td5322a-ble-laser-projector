"""The Delilah show: it must fit the projector, stay locked to the song's grid, never sit still, go dark before
every drop, and put no words on the wall but the title, the credits and our own. The lyric tests use neutral
placeholder text shaped like a pasted lyrics page: the song's words are not in this repo."""

import re
import unittest

from lightelf import show
from shows import delilah, motion, settings

OURS = delilah.cues(lyrics="")          # the show with no lines of the user's

PAGE = """Some Song (subtitle) Lyrics
12 Contributors
Translations
[Intro: Singer]
Alpha one two
Beta three (Hey you)
Gamma four five six
Pull me out of this
(Quiet aside)
[Pre-Drop: Singer]
Pull me out of this

[Drop: Singer]
Pull me out of this
You might also like
[Refrain: Singer]
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
[Pre-Drop: Singer]
Pull me out of this
[Drop: Singer]
(Whoa)
Pull me out of this
Hotel india, hotel india
Hotel india juliet faster
[Bridge: Singer & Other]
Kilo lima
Mike november (Oh my)
Kilo lima
Mike november
Kilo lima
Mike november
[Refrain: Singer]
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
[Pre-Drop: Singer]
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Delta echo foxtrot golf
Pull me out of this12Embed"""


def allowed_words() -> set[str]:
    words = set(delilah.OWN_WORDS)
    for text in (*delilah.CREDITS, settings.PARTY_NAME):
        words |= set(re.findall(r"[A-Z0-9.]+", text.upper()))
    return words


class Fits(unittest.TestCase):
    def test_the_show_builds_within_the_projectors_limits(self):
        self.assertGreater(len(OURS), 150)                       # a cue a bar or more, start to end
        for cue in OURS:
            if cue.kind == show.FRAME:
                self.assertLessEqual(len(cue.points), 160, cue.label)
            if show.is_program(cue):
                self.assertLessEqual(len(cue.scenes), 20, cue.label)
        for a, b in zip(OURS, OURS[1:]):
            self.assertGreaterEqual(b.at - a.at, 0.3, f"{a.label} -> {b.label}")

    def test_it_builds_with_a_pasted_page_too(self):
        self.assertGreater(len(delilah.cues(lyrics=PAGE)), 150)

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(OURS[-1].kind, show.BLACKOUT)
        self.assertLess(OURS[-1].at, delilah.DURATION)

    def test_program_lists_stay_chained_between_drawn_looks(self):
        """A list that follows a list skips the mode switch; without that a list a bar would not fit."""
        chained = [c for c in OURS if show.is_program(c) and len(c.commands) == 1]
        self.assertGreater(len(chained), 40)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_songs(self):
        self.assertAlmostEqual(delilah.bar(0), 1.554, places=2)
        self.assertAlmostEqual(delilah.bar(107) - delilah.bar(106), 4 * 60 / 133.996, places=4)
        self.assertIn("THE drop", delilah.where(delilah.bar(107) + 0.1))

    def test_a_fitted_list_lasts_its_beats_to_a_tenth(self):
        g = delilah.G
        for specs in (motion.lattice(), motion.star_chase(), motion.busy(motion.curtain())):
            for beats in (4, 5):
                total = sum(s.seconds for s in g.fit(specs, beats))
                self.assertAlmostEqual(total, round(10 * beats * g.beat) / 10, places=6)

    def test_cues_land_on_the_beat_grid(self):
        """Everything but the blackouts lands on a quarter beat of the song (a hook's punchline lands a
        quarter beat ahead of the sung word, so it writes itself in as the word is sung)."""
        for cue in OURS:
            if cue.kind == show.BLACKOUT:
                continue
            quarters = (cue.at - delilah.BAR0) / (delilah.BEAT / 4)
            self.assertAlmostEqual(quarters, round(quarters), places=3, msg=cue.label)
            if "'OF THIS'" not in cue.label:
                halves = (cue.at - delilah.BAR0) / (delilah.BEAT / 2)
                self.assertAlmostEqual(halves, round(halves), places=3, msg=cue.label)


class Moves(unittest.TestCase):
    def test_nothing_holds_longer_than_two_bars(self):
        lit = [c for c in OURS if c.kind != show.BLACKOUT]
        for a, b in zip(lit, lit[1:]):
            self.assertLessEqual(b.at - a.at, 2 * delilah.BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        """No look is a still picture: a Program list steps or has a continuous channel, a frame has motion."""
        for cue in OURS:
            if show.is_program(cue):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_the_configuration_changes_at_least_every_bar_in_the_drops(self):
        for first, last in ((19, 34), (43, 54), (59, 66), (107, 120), (123, 130)):
            ats = [c.at for c in OURS if delilah.bar(first) - 0.01 <= c.at <= delilah.bar(last) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * delilah.BAR + 0.01, f"bar {first}-{last} at {a:.1f}s")

    def test_most_lists_cut_on_eighths_or_faster(self):
        lists = [c for c in OURS if show.is_program(c)]
        fast = [c for c in lists if min(s.seconds for s in c.scenes) <= delilah.BEAT / 2 + 0.06]
        self.assertGreater(len(fast) / len(lists), 0.75)


class Drops(unittest.TestCase):
    def test_a_blackout_precedes_every_drop(self):
        """About three quarters of a second, as in the reel; shorter where the hook is sung into the drop, so
        the held "this" keeps the wall until the last moment."""
        hooked = (19, 43, 107)
        for n in delilah.DROPS:
            i = next(i for i, c in enumerate(OURS) if abs(c.at - delilah.bar(n)) < 1e-6)
            drop, dark = OURS[i], OURS[i - 1]
            self.assertEqual(dark.kind, show.BLACKOUT, f"bar {n}")
            self.assertEqual(drop.kind, show.FRAME, f"bar {n}")
            # dark from the blackout until the drop's frame starts to arrive
            want = delilah.HOOK_BLACKOUT if n in hooked else delilah.BLACKOUT
            self.assertAlmostEqual(drop.at - drop.seconds - dark.at, want, delta=0.05, msg=f"bar {n}")

    def test_the_hook_lands_on_the_vocal(self):
        """Before drop one the singer starts "pull me out of" on the downbeat of bar 18 and sings "this" on its
        third beat (measured on the song): the words land there, not half a bar early."""
        hook = [c for c in OURS if c.label.startswith("Hook 2")]
        self.assertAlmostEqual(hook[0].at, delilah.bar(18), places=3)
        self.assertAlmostEqual(hook[1].at, delilah.bar(18, 1.75), places=3)

    def test_the_risers_accelerate(self):
        scenes = delilah.G.riser(lambda i: motion.spec(motion.STAR8), 8, 0.3, 0.1)
        played = scenes[1:] + scenes[:1]              # lists are stored rotated: the second scene plays first
        lit = [s.seconds for s in played[0::2]]
        self.assertGreater(lit[0], lit[-1])
        self.assertEqual(played[-1].group, "dots")    # ends on the dark step

    def test_the_rainbow_waits_for_the_last_drop(self):
        before = [c for c in OURS if show.is_program(c) and c.at < delilah.bar(107)]
        for cue in before:
            self.assertFalse(any(s.channels.get("flow", 0) >= 128 for s in cue.scenes), cue.label)
        after = [c for c in OURS if show.is_program(c) and delilah.bar(107) <= c.at < delilah.bar(121)]
        self.assertTrue(any(s.channels.get("flow", 0) >= 128 for c in after for s in c.scenes))


class Words(unittest.TestCase):
    def test_only_the_title_the_credits_and_our_own_words_go_on_the_wall(self):
        ok = allowed_words()
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreater(len(texts), 25)
        for text in texts:
            for word in re.findall(r"[A-Z0-9.]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_the_hook_is_dressed_differently_every_time(self):
        hooks = [c.label for c in OURS if c.label.startswith("Hook")]
        notes = {re.sub(r"^Hook \d+[^:]*:? ?", "", label) for label in hooks}
        self.assertGreaterEqual(len({label.split()[1].rstrip(":") for label in hooks}), 7)      # seven hooks
        self.assertGreaterEqual(len(notes), 7)

    def test_the_artists_are_thanked_in_the_outro(self):
        credits = [c for c in OURS if getattr(c, "text", None) in delilah.CREDITS]
        self.assertEqual([c.text for c in credits], list(delilah.CREDITS))
        self.assertTrue(all(c.at >= delilah.bar(131) for c in credits))

    def test_text_moments_rotate_fonts_and_colours(self):
        table, _ = delilah.slots(PAGE)
        looks = [s.look for s in table if s.look and s.kind == "line"]
        self.assertGreaterEqual(len({look.font for look in looks}), 5)
        self.assertGreaterEqual(len({look.scheme for look in looks}), 6)
        self.assertGreaterEqual(len({look.style for look in looks}), 8)


class Lyrics(unittest.TestCase):
    def test_page_furniture_is_dropped(self):
        sections, pinned = delilah.parse_lyrics(PAGE)
        lines = [line.text for _, ls in sections for line in ls]
        self.assertFalse(pinned)
        self.assertFalse(any(re.search(r"Lyrics|Contributors|Translations|might also|Embed", t) for t in lines))
        self.assertEqual(lines[-1], "Pull me out of this")           # the glued "12Embed" is gone
        self.assertEqual([tag for tag, _ in sections],
                         ["intro", "pre-drop", "drop", "refrain", "pre-drop", "drop", "bridge", "refrain", "pre-drop"])

    def test_brackets_are_asides(self):
        sections, _ = delilah.parse_lyrics(PAGE)
        intro = sections[0][1]
        self.assertEqual((intro[1].text, intro[1].asides), ("Beta three", ["Hey you"]))
        self.assertEqual((intro[4].text, intro[4].asides), ("", ["Quiet aside"]))

    def test_headers_put_lines_on_their_own_section_of_the_song(self):
        table, _ = delilah.slots(PAGE)
        by_bar = {s.bar: s for s in table}
        self.assertEqual(by_bar[0].text, "Beta three")
        self.assertEqual(by_bar[3].text, "Hey you")                  # the first aside takes the intro's ad-lib slot
        self.assertEqual(by_bar[3].look.style, "whisper")
        self.assertTrue(all(by_bar[b].text == "Delta echo foxtrot golf" for b in range(35, 42)))
        self.assertEqual(by_bar[55].text, "Hotel india, hotel india")
        self.assertEqual([by_bar[b].text for b in (70, 71, 74, 75, 78, 79)], ["Kilo lima", "Mike november"] * 3)
        self.assertEqual(by_bar[73].text, "Oh my")
        self.assertTrue(all(by_bar[b].text == "Delta echo foxtrot golf" for b in range(99, 106)))
        self.assertTrue(by_bar[106].yours)                           # the title phrase went to the hook slot

    def test_what_has_no_room_is_reported_not_dropped_silently(self):
        _, notes = delilah.slots(PAGE)
        self.assertTrue(any("intro 1" in n and "ad-lib" in n for n in notes))     # the second intro aside
        self.assertTrue(any("drop 2" in n for n in notes))                        # the aside before the hook

    def test_repeats_are_never_shown_the_same_way_and_they_build(self):
        table, _ = delilah.slots(PAGE)
        for bars in (range(35, 42), range(99, 106)):
            shown = [s for s in table if s.bar in bars and not s.rest]
            self.assertGreaterEqual(len(shown), 3)
            self.assertIn(max(bars), [s.bar for s in shown])         # the last repeat is always one of them
            looks = [s.look for s in shown]
            self.assertEqual(len(set(looks)), len(looks))
            self.assertEqual([look.scale for look in looks], sorted(look.scale for look in looks))
            self.assertLess(looks[0].scale, looks[-1].scale)
            self.assertLess(looks[0].drive, looks[-1].drive)
            self.assertNotEqual(looks[0].scheme, looks[-1].scheme)

    def test_plain_lines_fill_the_phrases_in_order_and_pins_win(self):
        table, notes = delilah.slots("First line\nSecond line\nbar 94: Pinned here\nbar 60: Nowhere near")
        by_bar = {s.bar: s for s in table}
        self.assertEqual((by_bar[-0.75].text, by_bar[0].text), ("First line", "Second line"))
        self.assertEqual(by_bar[94].text, "Pinned here")
        self.assertTrue(any("bar 60" in n for n in notes))

    def test_long_lines_are_split_into_groups_that_fit(self):
        groups = motion.groups("ALPHA BETA GAMMA DELTA EPSILON ZETA", 4, "Futural", delilah.G.budget(2))
        self.assertGreater(len(groups), 1)
        self.assertEqual(" ".join(groups), "ALPHA BETA GAMMA DELTA EPSILON ZETA")
        for step in motion.text_steps("ALPHA BETA GAMMA DELTA", motion.Look("words", "Futural", "ice"), delilah.G, 8, 4):
            self.assertLessEqual(len(step.points), 150)

    def test_your_lines_stay_out_of_the_cue_labels(self):
        for cue in delilah.cues(lyrics=PAGE):
            for private in ("Delta echo", "Kilo lima", "Hotel india", "Alpha one"):
                self.assertNotIn(private.lower(), cue.label.lower())

    def test_the_report_gives_a_bar_and_a_time_for_every_phrase(self):
        report = delilah.slot_report(PAGE, words=False)
        self.assertIn("1:04.2", report)                 # bar 35
        self.assertNotIn("Delta", report)
        self.assertIn("Delta", delilah.slot_report(PAGE))


if __name__ == "__main__":
    unittest.main()
