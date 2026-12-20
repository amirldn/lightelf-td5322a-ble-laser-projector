"""The Delilah show (the third, led by pictures): it must fit the projector, stay locked to the song's grid, never
sit still, go dark before every drop, put a picture on the wall for every sung line as its word is sung, tell
the story a different way every time a line comes round, keep the rainbow for the last drop and thank the artists.
The lyric tests use neutral placeholder text shaped like a pasted lyrics page: the song's words are not in this repo."""

import re
import unittest

from lightelf import show
from shows import delilah, icons, motion, settings
from shows import illustrate as il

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
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
[Pre-Drop: Singer]
Pull me out of this
[Drop: Singer]
(Whoa)
Pull me out of this
Hotel india, hotel india
Hotel india juliet quebec
[Bridge: Singer & Other]
Kilo lima
Mike november oscar (Oh my)
Kilo lima
Mike november oscar
Kilo lima
Mike november oscar
[Refrain: Singer]
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
[Pre-Drop: Singer]
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Delta echo foxtrot golf sierra tango
Pull me out of this12Embed"""


OURS = delilah.cues(lyrics="")          # the show with no lines of the user's
SUNG = delilah.cues(lyrics=PAGE)        # the show with a page of lines
TABLE = {s.role: s for s in delilah.slots(PAGE)[0]}
REFRAINS = [[f"{name} {k}" for k in range(7)] for name in ("refrain", "again", "rise")]
LINES = ([f"intro {k}" for k in range(3)] + sum(REFRAINS, []) + ["music", "faster"]
         + [f"touch {k}" for k in range(5)] + [f"talk {k}" for k in range(4)])
ASIDES = ["hey", "laugh 0", "woo", "gasp 0", "gasp 1", "knew", "danced", "laugh 1", "play"]
HOOKS = [f"hook {k}" for k in (1, 2, 3, 4, 5, 8)]


def allowed_words() -> set[str]:
    words = set(delilah.OWN_WORDS)
    for text in (*delilah.CREDITS, settings.PARTY_NAME):
        words |= set(re.findall(r"[A-Z0-9.]+", text.upper()))
    return words


def arrival(cue: show.Cue, k: int) -> float:
    """When point k of a frame is out (a frame is drawn as it arrives)."""
    return cue.at - (len(cue.points) - 1 - k) / motion.WIRE


def of(cues: list, role: str) -> list:
    """The frames with a part for this phrase, and which parts: [(cue, [part index])]."""
    return [(c, [i for i, r in enumerate(c.roles) if r == role]) for c in cues if role in getattr(c, "roles", ())]


def look(cue: show.Cue) -> tuple:
    return (cue.names, tuple(cue.cnf), tuple(sorted({p[2] for p in cue.points if p[2]})))


class Fits(unittest.TestCase):
    def test_both_shows_build_within_the_projectors_limits(self):
        for cues in (OURS, SUNG):
            self.assertGreater(len(cues), 180)
            for cue in cues:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(len(cue.points), 160, cue.label)
                    self.assertLessEqual(max(max(abs(p[0]), abs(p[1])) for p in cue.points), 400, cue.label)
                if show.is_program(cue):
                    self.assertLessEqual(len(cue.scenes), 20, cue.label)
            for a, b in zip(cues, cues[1:]):                             # nothing overlaps: a gap between every two cues
                self.assertGreaterEqual(b.send_start - a.at, 0.35 - 1e-6, f"{a.label} -> {b.label}")

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(OURS[-1].kind, show.BLACKOUT)
        self.assertLess(OURS[-1].at, delilah.DURATION)


class Grid(unittest.TestCase):
    def test_the_grid_is_the_songs(self):
        self.assertAlmostEqual(delilah.bar(0), 1.554, places=2)
        self.assertAlmostEqual(delilah.bar(107) - delilah.bar(106), 4 * 60 / 133.996, places=4)
        for n, at in ((19, 35.59), (43, 78.57), (59, 107.23), (107, 193.20)):
            self.assertAlmostEqual(delilah.bar(n), at, delta=0.01)
        self.assertIn("THE drop", delilah.where(delilah.bar(107) + 0.1))

    def test_a_fitted_list_lasts_its_beats_to_a_tenth(self):
        g = delilah.G
        for specs in (motion.lattice(), motion.star_chase(), motion.busy(motion.curtain())):
            for beats in (4, 5):
                total = sum(s.seconds for s in g.fit(specs, beats))
                self.assertAlmostEqual(total, round(10 * beats * g.beat) / 10, places=6)

    def test_beams_land_on_the_beat(self):
        """Lists land on a half beat (a strobe squeezed in after a picture, on a quarter); pictures land where
        their words were measured, which is not on the grid."""
        for cue in OURS + SUNG:
            if show.is_program(cue):
                quarters = (cue.at - delilah.BAR0) / (delilah.BEAT / 4)
                self.assertAlmostEqual(quarters, round(quarters), places=3, msg=cue.label)
                if not cue.label.startswith("Tension"):
                    self.assertAlmostEqual(quarters / 2, round(quarters / 2), places=3, msg=cue.label)


class Moves(unittest.TestCase):
    def test_nothing_holds_longer_than_two_bars(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, 2 * delilah.BAR + 0.01, a.label)

    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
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

    def test_the_sung_parts_change_more_than_once_a_bar(self):
        """The parts with a voice and no drums were the slow ones: now a picture on the line and one on its word."""
        for first, last, least in ((35, 42, 2.0), (69, 88, 1.0), (92, 99, 2.0), (99, 106, 1.5)):
            n = len([c for c in SUNG if delilah.bar(first) <= c.at < delilah.bar(last) and c.kind != show.BLACKOUT])
            self.assertGreaterEqual(n / (last - first), least, f"bars {first}-{last}")

    def test_most_lists_cut_on_eighths_or_faster(self):
        lists = [c for c in OURS if show.is_program(c)]
        fast = [c for c in lists if min(s.seconds for s in c.scenes) <= delilah.BEAT / 2 + 0.06]
        self.assertGreater(len(fast) / len(lists), 0.75)


class Drops(unittest.TestCase):
    def test_the_first_beam_lands_on_each_drop_after_black(self):
        for cues in (OURS, SUNG):
            for n in delilah.DROPS:
                at = delilah.bar(n)
                i = next(i for i, c in enumerate(cues) if c.label == f"blackout before bar {n}")
                dark, drop = cues[i:i + 2]
                self.assertEqual(dark.kind, show.BLACKOUT)
                if n in delilah.HOOKED:
                    self.assertAlmostEqual(at - dark.at, delilah.HOOK_BLACKOUT)
                    self.assertEqual(drop.kind, show.FRAME)
                    self.assertTrue(drop.points[1][2])
                    self.assertAlmostEqual(drop.at - drop.seconds * (1 - 2 / len(drop.points)), at)
                else:
                    self.assertAlmostEqual(at - dark.at, delilah.BLACKOUT)
                    self.assertTrue(show.is_program(drop))
                    self.assertAlmostEqual(drop.at, at)

    def test_the_drop_out_of_the_gasp_starts_its_first_post_on_the_kick(self):
        drop = next(c for c in OURS if c.label.startswith("DROP 3:"))
        dark = next(i for i, p in enumerate(drop.points) if p[2]) - 1
        self.assertGreaterEqual(dark / motion.WIRE, 0.30)
        self.assertEqual(len(drop.points) - dark, 18)
        self.assertAlmostEqual(drop.at - drop.seconds * 16 / len(drop.points), delilah.bar(59))

    def test_the_hook_lands_on_the_vocal(self):
        """Before drop one the singer starts the hook on the downbeat of bar 18 and sings its last word on the
        third beat (measured on the song): the words land there, the last a quarter beat ahead so it writes
        itself in as it is sung. The same before the other drops the hook is sung into."""
        hook = [c for c in OURS if c.label.startswith("Hook 2")]
        self.assertAlmostEqual(hook[0].at, delilah.bar(18), places=3)
        self.assertAlmostEqual(hook[1].at, delilah.bar(18, 1.75), places=3)
        self.assertEqual((hook[0].text, hook[1].text), ("PULL ME OUT", "OF THIS"))
        self.assertTrue(hook[0].names)                                   # and there is a picture with them
        for k, n in ((4, 42), (8, 106)):
            a, b = [c for c in OURS if c.label.startswith(f"Hook {k}")]
            self.assertAlmostEqual(a.at, delilah.bar(n, delilah.ONSETS["hooks"][n]), places=3)
            self.assertAlmostEqual(b.at, delilah.bar(n, delilah.HOOK_LAST), places=3)

    def test_the_risers_accelerate(self):
        scenes = delilah.G.riser(lambda i: motion.spec(motion.STAR8), 8, 0.3, 0.1)
        played = scenes[1:] + scenes[:1]              # lists are stored rotated: the second scene plays first
        lit = [s.seconds for s in played[0::2]]
        self.assertGreater(lit[0], lit[-1])
        self.assertEqual(played[-1].group, "dots")    # ends on the dark step

    def test_the_rainbow_waits_for_the_last_drop(self):
        """No flowing-rainbow list and no drawing in more than four colours before bar 107; plenty after."""
        flowing = lambda c: any(s.channels.get("flow", 0) >= 128 for s in c.scenes)
        colours = lambda c: len({p[2] for p in c.points if p[2]})
        for cues in (OURS, SUNG):
            early = [c for c in cues if c.at < delilah.bar(107) - 0.01]
            self.assertFalse(any(flowing(c) for c in early if show.is_program(c)))
            for cue in early:
                if cue.kind == show.FRAME:
                    self.assertLessEqual(colours(cue), 4, cue.label)
            late = [c for c in cues if delilah.bar(107) - 0.01 <= c.at < delilah.bar(131)]
            self.assertGreaterEqual(sum(flowing(c) for c in late if show.is_program(c)), 8)
            self.assertGreaterEqual(sum(colours(c) >= 5 for c in late if c.kind == show.FRAME), 8)


class Pictures(unittest.TestCase):
    def test_every_sung_line_gets_a_picture_and_it_lands_on_its_word(self):
        """Every line, aside and hook, with the lyrics page and without it: at least one picture, and every part
        drawn for it is whole within a tenth of a second of the measured onset it was scored for; the first of
        them as the phrase starts."""
        for cues, table in ((SUNG, TABLE), (OURS, {s.role: s for s in delilah.slots("")[0]})):
            for role in LINES + ASIDES + HOOKS:
                mine, onset = of(cues, role), delilah.bar(table[role].bar)
                self.assertTrue(any(c.names[i] for c, parts in mine for i in parts if i < len(c.names)), role)
                whens = []
                for cue, parts in mine:
                    for i in parts:
                        when, k, how = cue.lands[i]
                        self.assertEqual(how, "whole", role)
                        self.assertLessEqual(abs(arrival(cue, k) - when), 0.1, f"{role}: {arrival(cue, k) - when:+.2f} s from its word")
                        whens.append(when)
                self.assertAlmostEqual(min(whens), onset, delta=0.01, msg=role)

    def test_the_refrain_is_on_the_sung_line_not_a_bar_behind_it(self):
        """A line a bar, starting 0.15 of a beat after the bar line, its key word on beat 2 (measured): a picture
        whole on each, in all three passes (the last pass strobes instead in its even bars)."""
        for first, roles in zip((35, 92, 99), REFRAINS):
            for k, role in enumerate(roles):
                whens = sorted(round((c.lands[i][0] - delilah.bar(first + k)) / delilah.BEAT, 2) for c, parts in of(SUNG, role) for i in parts)
                self.assertEqual(whens[0], delilah.ON, role)
                if first != 99 or k in (0, 2, 4):
                    self.assertEqual(whens, [delilah.ON, delilah.KEY], role)

    def test_the_bridge_lines_are_where_they_are_sung(self):
        beats = lambda role: [round((c.lands[i][0] - delilah.BAR0) / delilah.BEAT, 3) for c, parts in of(SUNG, role) for i in parts]
        self.assertEqual(beats("touch 0"), [69 * 4 + 1.375, 69 * 4 + 2.25])
        self.assertEqual(beats("talk 0"), [71 * 4 + 1.375, 71 * 4 + 2.25])
        self.assertEqual(beats("touch 4"), [85 * 4 + 1.375])

    def test_a_line_that_comes_round_again_never_looks_the_same(self):
        for roles in REFRAINS + [[f"touch {k}" for k in range(5)], [f"talk {k}" for k in range(4)], HOOKS]:
            for cues in (OURS, SUNG):
                looks = [tuple(look(c) for c, _ in of(cues, role)) for role in roles]
                self.assertEqual(len(set(looks)), len(roles), roles[0])
        every = [tuple(look(c) for c, _ in of(SUNG, role)) for roles in REFRAINS for role in roles]
        self.assertEqual(len(set(every)), 21)                            # nor the same in another pass

    def test_the_figure_is_lifted_a_step_at_a_time_and_the_line_settles(self):
        """The story inside the first refrain: out of the hole step by step (the rescue icon's four steps, in
        order, in its last four lines), while the jagged line ends almost flat."""
        drawn = lambda name, k: icons.icon(name, k, ("white", "cyan"), 300)
        firsts = [of(OURS, f"refrain {k}")[0][0] for k in range(3, 7)]
        self.assertEqual([len(c.points) for c in firsts], [len(drawn("rescue", k)) for k in range(4)])
        height = lambda c: max(p[1] for p in c.points if p[2] == motion.C["white"])
        self.assertEqual([height(c) for c in firsts], sorted(height(c) for c in firsts))
        swing = lambda k: max(p[1] for p in drawn("calm", k)) - min(p[1] for p in drawn("calm", k))
        self.assertEqual([swing(k) for k in range(4)], sorted((swing(k) for k in range(4)), reverse=True))

    def test_pictures_outnumber_frames_of_words_alone(self):
        for cues in (OURS, SUNG):
            frames = [c for c in cues if c.kind == show.FRAME]
            pictures = [c for c in frames if any(getattr(c, "names", ()))]
            words = [c for c in frames if getattr(c, "text", None) and not any(getattr(c, "names", ()))]
            self.assertGreaterEqual(len(pictures), 100)
            self.assertGreater(len(pictures), 6 * len(words))
            for first, name in delilah.SECTIONS[:-1]:                        # and in every part of the song but the credits
                last = next((f for f, _ in delilah.SECTIONS if f > first), 139)
                inside = lambda cs: [c for c in cs if delilah.bar(first) - 0.6 <= c.at < delilah.bar(last) - 0.6]
                self.assertGreater(len(inside(pictures)), len(inside(words)), name)

    def test_the_morphs_keep_their_points(self):
        """A metamorphosis is the same stroke moved: every keyframe has the same number of points."""
        for name in ("unravel",):
            counts = {len(icons.icon(name, k)) for k in range(icons.ICONS[name].steps)}
            self.assertEqual(len(counts), 1, name)
        a, b = il.resample([[0, 0], [10, 0]], 9), il.resample([[0, 0], [0, 10], [10, 10]], 9)
        self.assertEqual(il.blend(a, b, 0), a)
        self.assertEqual(il.blend(a, b, 1), b)

    def test_lettering_can_ride_bend_and_burst(self):
        flat = motion.lettering("DELILAH", "Futural", "white", 120, budget=60)
        self.assertEqual(len(il.ride(flat)), len(flat))
        self.assertGreater(max(p[1] for p in il.bend(flat, 240)), min(p[1] for p in il.bend(flat, 240)) + 100)
        sparks = il.scatter(flat, most=8)
        self.assertEqual(len(sparks), 40)
        self.assertEqual(sum(1 for p in sparks if not p[2]), 8)


class Words(unittest.TestCase):
    def test_without_the_page_only_the_title_the_credits_and_our_own_words_go_on_the_wall(self):
        ok = allowed_words()
        texts = [c.text for c in OURS if getattr(c, "text", None)]
        self.assertGreater(len(texts), 12)
        for text in texts:
            for word in re.findall(r"[A-Z0-9.]+", text.upper()):
                self.assertIn(word, ok, text)

    def test_with_the_page_a_line_shrinks_to_its_key_word_inside_the_picture(self):
        shown = {c.text for c in SUNG if getattr(c, "text", None)} - {c.text for c in OURS if getattr(c, "text", None)}
        self.assertEqual(shown, {"SIERRA", "HOTEL", "QUEBEC", "KILO", "MIKE"})
        for cue in SUNG:
            if getattr(cue, "text", None) in shown:
                self.assertTrue(any(cue.names), cue.label)               # never a word alone

    def test_the_hook_is_dressed_differently_every_time(self):
        hooks = [c.label for c in OURS if c.label.startswith("Hook")]
        notes = {re.sub(r"^Hook \d+[^:]*:? ?", "", label) for label in hooks}
        self.assertGreaterEqual(len({label.split()[1].rstrip(":") for label in hooks}), 7)      # seven hooks
        self.assertGreaterEqual(len(notes), 7)

    def test_the_artists_are_thanked_in_the_outro_and_can_be_read(self):
        """Two bars each: a full line takes over a second to arrive and trace in."""
        credits = [c for c in OURS if getattr(c, "text", None) in delilah.CREDITS]
        self.assertEqual([c.text for c in credits], list(delilah.CREDITS))
        self.assertTrue(all(c.at >= delilah.bar(131) for c in credits))
        for cue in credits:
            after = OURS[OURS.index(cue) + 1]
            self.assertAlmostEqual(after.at - cue.at, 2 * delilah.BAR, delta=0.01, msg=cue.text)
            self.assertGreaterEqual(after.send_start - cue.at, 1.5, cue.text)


class Lyrics(unittest.TestCase):
    def test_page_furniture_is_dropped(self):
        sections, pinned = delilah.parse_lyrics(PAGE)
        lines = [line.text for _, ls in sections for line in ls]
        self.assertFalse(pinned)
        self.assertFalse(any(re.search(r"Lyrics|Contributors|Translations|might also|Embed", t) for t in lines))
        self.assertEqual(lines[-1], "Pull me out of this")           # the glued "12Embed" is gone
        self.assertEqual([tag for tag, _ in sections],
                         ["intro", "pre-drop", "drop", "refrain", "pre-drop", "drop", "bridge", "refrain", "pre-drop"])

    def test_headers_put_lines_on_their_own_section_of_the_song(self):
        self.assertEqual(TABLE["intro 1"].text, "Beta three")
        self.assertEqual(TABLE["hey"].text, "Hey you")               # the first aside takes the intro's first ad-lib
        self.assertTrue(all(TABLE[role].text == "Delta echo foxtrot golf sierra tango" for role in REFRAINS[0] + REFRAINS[1][:4] + REFRAINS[2]))
        self.assertFalse(TABLE["again 4"].text)                      # this page writes the second refrain out four times
        self.assertEqual((TABLE["music"].text, TABLE["faster"].text), ("Hotel india, hotel india", "Hotel india juliet quebec"))
        self.assertEqual([TABLE[f"{name} {k}"].text for k in range(3) for name in ("touch", "talk")], ["Kilo lima", "Mike november oscar"] * 3)
        self.assertTrue(TABLE["hook 8"].yours)                       # the title phrase went to the hook slot

    def test_the_lines_come_at_the_measured_onsets(self):
        at = lambda role: (int(TABLE[role].bar // 1), round(TABLE[role].bar % 1 * 4, 3))
        self.assertEqual(at("refrain 3"), (38, 0.15))
        self.assertEqual(at("rise 6"), (105, 0.15))
        self.assertEqual(at("touch 1"), (73, 1.375))
        self.assertEqual(at("talk 2"), (79, 1.375))
        self.assertEqual(at("hook 2"), (18, 0.0))

    def test_your_lines_stay_out_of_the_cue_labels(self):
        for cue in SUNG:
            for private in ("delta", "echo", "golf", "kilo", "lima", "hotel", "india", "alpha", "mike", "november", "quebec", "juliet", "sierra", "tango", "oscar"):
                self.assertNotIn(private, cue.label.lower())

    def test_the_reports_place_every_phrase_without_its_words(self):
        report = delilah.slot_report(PAGE, words=False)
        self.assertIn("1:04.3", report)                 # refrain line 1: bar 35, just after the bar line
        self.assertNotIn("Delta", report)
        self.assertIn("Delta", delilah.slot_report(PAGE))
        pictures = delilah.picture_report(PAGE)
        for role in LINES + ASIDES + HOOKS:
            self.assertRegex(pictures, rf"(?m)^  {role} ", role)
        self.assertFalse(re.search(r"(?i)delta|golf|sierra|kilo|hotel|mike", pictures))


if __name__ == "__main__":
    unittest.main()
