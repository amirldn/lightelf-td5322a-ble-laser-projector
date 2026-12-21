"""The NYE countdown: midnight lands exactly, nothing warm before it, and the clock pulse hands over to Eagle Rock."""

import math
import unittest
from unittest import mock

from lightelf import art, show
from lightelf.program import MAX_SCENES
from shows import brand, choreo, eagle_rock, nye_countdown, reel, settings

COOL_FRAME = {art.COLORS[c] for c in ("blue", "cyan", "purple", "white")} | {0}
COOL_PROGRAM = {choreo.WHITE, choreo.VIOLET, choreo.BLUE}


class CountdownTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scenes = {}                      # cue id -> its Program scene list
        original = nye_countdown.program

        def program(at, label, scene, **live):
            cue = original(at, label, scene, **live)
            cls.scenes[id(cue)] = scene if isinstance(scene, list) else [scene]
            return cue

        with mock.patch.object(nye_countdown, "program", program):
            cls.cues = show.build(nye_countdown.cues())   # raises if any cue cannot be sent in time

    def at(self, t):
        return [c for c in self.cues if abs(c.at - t) < 1e-9]

    def test_minute_markers_and_full_song(self):
        self.assertEqual(self.cues[0].at, -600)
        for minutes in range(10, 0, -1):
            self.assertEqual(self.at(-minutes * 60)[0].label, f"{minutes}:00")
        self.assertAlmostEqual(self.cues[-1].at, eagle_rock.DURATION - eagle_rock.DROP)
        from shows.night import COUNTDOWN_END
        self.assertLess(self.cues[-1].at, COUNTDOWN_END)
        self.assertLess(COUNTDOWN_END - (eagle_rock.DURATION - eagle_rock.DROP), 10)

    def test_midnight_lands_exactly_over_the_one(self):
        from lightelf.program import enter_command
        hit = self.at(-nye_countdown.DRAWING_APPEARS)
        self.assertEqual(len(hit), 1)
        i = self.cues.index(hit[0])
        one, tiny, star = self.cues[i-2:i+1]
        self.assertEqual(one.label, "1 still, huge")
        self.assertGreaterEqual(tiny.at - (one.at + nye_countdown.DRAWING_APPEARS), .4)    # the 1 is readable
        self.assertGreaterEqual(star.send_start - tiny.at, .3)                             # so is the white star
        self.assertGreaterEqual(min(one.slack, tiny.slack, star.slack), show.MIN_SLACK_SECONDS)
        self.assertEqual(len(tiny.commands), 1)
        self.assertEqual(show.standalone(tiny), tiny.commands + [enter_command()])

    def test_animated_lists_open_on_their_first_look_from_either_slot(self):
        """The projector opens a list on slot one while the last list's step is still running, else on slot two.
        On 2026-12-21 a 25.5 s hold in slot one hid the white hit at midnight and every firework shell."""
        for cue in self.cues:
            scenes = self.scenes.get(id(cue), [])
            if len(scenes) > 1:
                self.assertLess(scenes[0].seconds, 1, cue.label)
        for label in ("A tiny white star", "The ring bursts", "Fireworks · gold shell", "Fireworks · green shell", "Drum roll",
                      "Third drop", "Haze · the light drains"):
            lead, first, *rest = self.scenes[id(next(c for c in self.cues if c.label.startswith(label)))]
            self.assertEqual((lead.seconds, lead.values()[:-1]), (.1, first.values()[:-1]), label)
            self.assertTrue(rest)

    def test_no_card_is_sent_while_an_animation_graphic_clears(self):
        """The drawing after an Animation graphic took 0.75 s to appear, and the card sent meanwhile was lost."""
        for before, drawing, after in zip(self.cues, self.cues[1:], self.cues[2:]):
            if "animation_" in before.motion and not show.is_program(drawing) and drawing.points:
                self.assertGreaterEqual(after.send_start - drawing.at, 1, after.label)

    def test_place_to_be_answers_with_the_party_title_before_thirty(self):
        i = self.cues.index(self.at(-30)[0])
        lyric, reply, title, thirty = self.cues[i-3:i+1]
        self.assertEqual([lyric.label, reply.label, title.label],
                         ["the PLACE TO BE is", "RIGHT HERE", "A-Knot · answer"])
        self.assertAlmostEqual(lyric.at + eagle_rock.DROP, 25.42)
        # The small cyan words frame the larger white phrase.
        for side in (-1, 1):
            ys = [y for x, y, c, _ in lyric.points if c == art.COLORS["cyan"] and side * y > 0]
            self.assertLessEqual(max(ys) - min(ys), 50)
        self.assertAlmostEqual(reply.at + eagle_rock.DROP, 26.74)
        self.assertEqual(title.points, brand.lockup())
        for cue, following in ((lyric, reply), (reply, title), (title, thirty)):
            self.assertGreaterEqual(following.send_start - cue.at, .40, cue.label)

    def test_thirty_count_returns_to_effects(self):
        i = self.cues.index(self.at(-30)[0])
        for j, n in enumerate((30, 29, 28)):
            cue = self.cues[i+j]
            self.assertEqual((cue.at, cue.label), (-n, f"{n} in a ring"))
            self.assertGreaterEqual(self.cues[i+j+1].send_start - cue.at, .45)
        self.assertEqual(self.cues[i+3].label, "A-Knot · focus")

    def test_the_ring_closes_for_ten_minutes_then_drains_and_bursts(self):
        """One open ring grows on every minute marker, closes at 28, shrinks with the bass and bursts after midnight."""
        from shows import motion as m
        def sweep(cue):
            ring = [(x, y) for x, y, *_ in cue.points if (x * x + y * y) ** .5 > 260]
            return sum(((bx - ax) ** 2 + (by - ay) ** 2) ** .5 for (ax, ay), (bx, by) in zip(ring, ring[1:])) \
                / max((x * x + y * y) ** .5 for x, y in ring)
        turns = [sweep(self.at(-t)[0]) for t in (*range(600, 0, -60), 30, 29, 28)]
        self.assertEqual(turns, sorted(turns))
        self.assertEqual(len({round(t, 2) for t in turns}), len(turns))
        first, last = self.at(-29)[0], self.at(-28)[0]
        gap = lambda c: (lambda r: abs(r[0][0] - r[-1][0]) + abs(r[0][1] - r[-1][1]))(
            [(x, y) for x, y, *_ in c.points if (x * x + y * y) ** .5 > 260])
        self.assertGreater(gap(first), 30)
        self.assertLess(gap(last), 5)

        drain = next(c for c in self.cues if "drains" in c.label)
        scenes = self.scenes[id(drain)]
        order = scenes[1:]
        sizes = [s.channels["size"] for s in order]
        self.assertEqual(sizes, sorted(sizes))                     # 0 is full size, 226 a thread
        self.assertAlmostEqual(drain.at + sum(s.seconds for s in order[:-1]), -21.9, delta=.2)   # the bass stops at -21.75
        burst = self.at(eagle_rock.BAR)[0]
        self.assertEqual([s.picture for s in self.scenes[id(burst)][1:]], [m.RING] * 12 + [m.SWIRL])

    def test_the_ceiling_only_ever_uses_the_top_of_the_wall(self):
        ceiling = [c for c in self.cues if c.label.startswith("Haze · the ceiling at")]
        heights = [{y for _, y, *_ in c.points} for c in ceiling]
        self.assertEqual(heights, [{310}, {260}, {210}, {165}, {310}, {120}])
        self.assertTrue(all(c.cnf is None for c in ceiling))       # nothing scrolls or turns it down into the room

    def test_every_shell_bursts_before_the_next_cue(self):
        for cue, following in zip(self.cues, self.cues[1:]):
            if cue.label.startswith("Fireworks") and cue.label.endswith("shell"):
                scenes = self.scenes[id(cue)]
                launch = sum(s.seconds for s in scenes[1:4])
                self.assertGreaterEqual(following.send_start - cue.at - launch, .5, cue.label)

    def test_one_digit_a_second(self):
        count = [c for c in self.cues if -10.5 <= c.at <= -1 and c.kind == show.FRAME]
        shows = [c.at + nye_countdown.DRAWING_APPEARS for c in count]
        for n, at in zip(range(10, 0, -1), shows):
            self.assertAlmostEqual(at, -n, delta=.26 if n < 3 else .06)     # 2 and 1 come early, for the star's build
        self.assertEqual([c.label.split()[0] for c in count], [str(n) for n in range(10, 0, -1)])
        self.assertTrue(all(c.cnf is None for c in count[-3:]), "3-2-1 stand still")

    def test_no_new_year_before_midnight(self):
        for cue in self.cues:
            if cue.at < 0:
                self.assertNotIn("HAPPY", cue.label.upper(), cue.label)
                self.assertNotIn("2027", cue.label, cue.label)

    def test_only_cool_colours_before_midnight(self):
        for cue in self.cues:
            if cue.at >= -nye_countdown.DRAWING_APPEARS:     # the rainbow star, which appears at zero
                break
            self.assertIsNone(cue.effect, f"{cue.label}: built-ins come in their own colours")
            if cue.kind == show.FRAME:
                self.assertLessEqual({p[2] for p in cue.points}, COOL_FRAME, cue.label)
            scenes = self.scenes.get(id(cue), [])
            onset = cue.at
            for scene in scenes[1:] + scenes[:1]:
                if onset >= 0:
                    break
                self.assertIn(scene.channels.get("color"), COOL_PROGRAM, cue.label)
                onset += scene.seconds

    def test_tiny_white_star_builds_into_24_rainbow_beams(self):
        from shows import motion as m
        star = self.at(-nye_countdown.DRAWING_APPEARS)[0]
        tiny = self.cues[self.cues.index(star) - 1]
        grow = self.scenes[id(tiny)][1:]
        self.assertTrue(all(s.channels["color"] == m.WHITE for s in grow))
        sizes = [s.channels["size"] for s in grow]
        self.assertEqual(sizes, sorted(sizes, reverse=True))        # 0 is full size: it only ever grows
        self.assertGreater(min(sizes), 100)                         # and stays small, to leave the star its size
        tips = [p for p in star.points if p[2]]
        angles = {round(math.degrees(math.atan2(y, x))) % 360 for x, y, *_ in star.points}
        self.assertEqual(len(angles), 24)
        self.assertEqual(len({p[2] for p in tips}), 6)
        self.assertGreater(max(math.hypot(x, y) for x, y, *_ in star.points), 300)
        self.assertGreaterEqual(star.cnf[6], 200)                   # spinning fast
        for bar in (1, 2, 3):
            self.assertTrue(show.is_program(self.at(bar * eagle_rock.BAR)[0]))

    def test_rainbow_year_pulses_upright_between_fireworks(self):
        for t in (8 * eagle_rock.BAR, 194.95 - eagle_rock.DROP):
            cue = self.at(t)[0]
            self.assertEqual(cue.points, art.shift(brand.year_lockup("2027", "rainbow"), scale=1.25))
            self.assertEqual(cue.cnf[5], 110)
            self.assertFalse(any(cue.cnf[6:11]))  # no rotation, flip or scroll through the digits
            following = self.cues[self.cues.index(cue) + 1]
            self.assertTrue(following.label.startswith("Fireworks"))
            self.assertGreaterEqual(following.send_start - cue.at, .8)

    def test_two_tempos_and_live_returns(self):
        clock_lists = [c for c in self.cues if -300 <= c.at < -eagle_rock.DROP and show.is_program(c)]
        self.assertGreaterEqual(len(clock_lists), 10)
        for cue in clock_lists:
            self.assertAlmostEqual(cue.at % reel.BAR, 0, places=6, msg=cue.label)
        self.assertEqual(eagle_rock.DROP, 59.46)
        self.assertTrue(self.at(2 * eagle_rock.BAR)[0].label.startswith("Supernova"))
        for onset in (92.92, 137.05, 181.19, 261.81):
            hit = self.at(onset - eagle_rock.DROP)[0]
            previous = self.cues[self.cues.index(hit) - 1]
            if onset == 137.05:
                self.assertEqual(previous.label, "ok back here")
            else:
                self.assertEqual(previous.kind, show.BLACKOUT)
            follow = self.at(hit.at + eagle_rock.BAR)[0]
            if onset == 181.19:
                self.assertTrue(follow.label.startswith("A-Knot 3D ·"))
            else:
                self.assertTrue(show.is_program(follow))
        lists = [self.scenes[id(c)] for c in self.cues if show.is_program(c)
                 and c.at > 0 and " · " in c.label and "Fireworks" not in c.label and len(self.scenes[id(c)]) > 1]
        # The illustrated audience thanks and the funding cards together take two encore bars.
        labels = {c.label for c in self.cues}
        short_encore = {"FOR SAFARI COSTUME EFFORTS", "BIG THANKS TO"} <= labels
        # Count the remaining beat-grid phrases separately from the live snare roll
        # and the two stationary chip reminder cards.
        self.assertGreaterEqual(len(lists), 13 if short_encore else 15)
        self.assertEqual(sum(c.label.startswith("Encore ·") and show.is_program(c) for c in self.cues),
                         2 if short_encore else 4)
        for scenes in lists:
            self.assertLessEqual(min(abs(sum(s.seconds for s in scenes) - n * eagle_rock.BAR)
                                     for n in (1, 2)), .051)

    def test_knot_detail_to_3d_on_fourth_drop(self):
        hit = 181.19 - eagle_rock.DROP
        sequence = [self.at(hit + bar * eagle_rock.BAR)[0] for bar in range(-5, 4)]
        details, black, orbit, exit_cue = sequence[:4], sequence[4], sequence[5:8], sequence[8]
        self.assertTrue(all(c.label.startswith("A-Knot detail ·") for c in details))
        self.assertEqual(black.kind, show.BLACKOUT)
        self.assertTrue(all(c.label.startswith("A-Knot 3D ·") for c in orbit))
        self.assertTrue(show.is_program(exit_cue))
        # Geometric steps must still be distinct with all the colour stripped off.
        poses = details + orbit
        self.assertEqual(len({tuple((x, y) for x, y, *_ in c.points) for c in poses}), 7)
        self.assertTrue(all(c.kind == show.FRAME and c.points for c in poses))
        self.assertTrue(any(c.cnf and c.cnf[11] for c in orbit))
        self.assertGreaterEqual(len({p[2] for c in poses for p in c.points if p[2]}), 6)
        # The next progressive draw must leave time to see each finished pose and the black.
        for cue, following in zip(sequence, sequence[1:]):
            self.assertGreaterEqual(following.send_start - cue.at, .5, cue.label)

    def test_haze_breaks_fireworks_and_chip(self):
        from shows import signage
        haze = [c for c in self.cues if c.label.startswith("Haze ·")]
        self.assertGreaterEqual(len(haze), 6)  # the outdoor fireworks get a full blackout
        self.assertTrue(any(c.at < -30 for c in haze))
        self.assertEqual(self.at(207.55 - eagle_rock.DROP)[0].label, "Haze · spinning sheet")
        self.assertTrue(all(len(c.points or []) <= 90 for c in haze))
        fireworks = [c for c in self.cues if "Fireworks" in c.label]
        self.assertGreaterEqual(sum(0 < c.at < 25 for c in fireworks), 4)
        self.assertFalse(any(45 < c.at < 120 for c in fireworks))
        self.assertGreaterEqual(sum(120 < c.at < 175 for c in fireworks), 5)
        self.assertGreaterEqual(sum("A-Knot" in c.label and "2027" in c.label for c in self.cues), 4)
        for face in (signage.chip_front(), signage.chip_back()):
            self.assertTrue(any(c.at > 0 and c.points == face for c in self.cues))
        for cue in self.cues:
            for phrase in ("THANKS FOR COMING", "COUNT WITH ME", "PLACES", "MAP PIN"):
                self.assertNotIn(phrase, cue.label.upper())
            if "TO BE" in cue.label.upper():
                self.assertEqual(cue.label, "the PLACE TO BE is")

    def test_lists_are_sent_without_the_mode_switch(self):
        """With the switch after it, a list came up 0.4-0.5 s before its beat. The host keeps the encore as it was."""
        lists = [c for c in self.cues if show.is_program(c)]
        self.assertEqual([c.label for c in lists if len(c.commands) != 1], ["Encore · pinwheel"])
        for cue in lists:
            self.assertEqual(len(show.standalone(cue)), 2)

    def test_never_a_parked_dot(self):
        for cue in self.cues:
            if cue.kind == show.FRAME:
                lit = [p for p in cue.points if p[2]]
                span = max(max(p[0] for p in lit) - min(p[0] for p in lit), max(p[1] for p in lit) - min(p[1] for p in lit))
                self.assertGreaterEqual(span, 60, cue.label)

    def test_the_beats_the_host_asked_to_keep(self):
        labels = " | ".join(c.label for c in self.cues)
        for needle in ("ARE YOU READY", nye_countdown.PARTY_NAME, "Rainbow 2027", "Claude", "False finale", "A-Knot"):
            self.assertIn(needle, labels)
        self.assertLess(next(c.at for c in self.cues if "ARE YOU READY" in c.label), -10)

    def test_live_vocal_cues_and_simple_credits(self):
        labels = [c.label for c in self.cues]
        for title in ("WOOOO", "MEOW", "THIS LASER SHOW WAS", "BROUGHT TO YOU BY", "Claude", "& chatjippity"):
            self.assertIn(title, labels)
        i = labels.index("CAN I GET A HOH YEAHH??")
        self.assertAlmostEqual(self.cues[i].at + eagle_rock.DROP, 160.63)
        self.assertEqual(self.cues[i + 1].label, "MEOW")
        self.assertAlmostEqual(self.cues[i + 1].send_start - self.cues[i].at, 5, delta=.05)
        self.assertIsNone(self.cues[i].cnf)
        for time, picture in zip((214.53, 217.29, 220.05), (11, 46, 32)):
            cue = self.at(time - eagle_rock.DROP)[0]
            self.assertEqual(self.scenes[id(cue)][0].picture, picture)
        self.assertFalse(any("gear change" in label for label in labels))

    def test_stationary_warning_has_one_blink_at_both_starts(self):
        for start in (-600, -120):
            index = self.cues.index(self.at(start)[0])
            poses = self.cues[index + 1:index + 4]
            self.assertTrue(all(c.label == "EPILEPSY WARNING" and c.cnf is None for c in poses))
            opened, closed, reopened = (c.points for c in poses)
            self.assertEqual(opened, reopened)
            self.assertNotEqual(opened, closed)
            self.assertEqual([p for p in opened if p[1] > -80], [p for p in closed if p[1] > -80])
        for c in self.cues:
            self.assertNotRegex(c.label.lower(), r"tape|spool|cassette|close your eyes")

    def test_live_break_and_private_captions(self):
        captions = {"call": "ONE", "reply": "TWO", "gear": "GO", "brake": "WAIT"}
        with mock.patch.object(settings, "NYE_CAPTIONS", captions):
            score = show.build(nye_countdown.cues())
        hits = [(round(c.at + eagle_rock.DROP, 2), c.label) for c in score if c.label.startswith("Vocal ·")]
        self.assertEqual(hits, [(86.18, "Vocal · brake"), (88.52, "Vocal · first gear")])
        with mock.patch.object(settings, "NYE_CAPTIONS", {}):
            bare = show.build(nye_countdown.cues())
        self.assertFalse(any(c.label.startswith("Vocal ·") for c in bare))

    def test_fireworks_interlude_and_recall(self):
        cues = [c for c in self.cues if 40 < c.at < 102]
        labels = [c.label for c in cues]
        words = ["DANCE!", "(okay lasers are taking a break)", "GO WATCH the FIREWORKS",
                 "BEHIND YOU!", "be back soon", "ok back here", "ITS 2027,", "TIME TO HIT THE GYM",
                 "YEAH BOI", "CAN I GET A HOH YEAHH??"]
        self.assertEqual([label for label in labels if label in words], words)
        for label in words[:-1]:
            i = labels.index(label)
            self.assertGreaterEqual(cues[i+1].send_start - cues[i].at, 2, label)
        i = labels.index("BEHIND YOU!")
        self.assertEqual(labels[i-2:i], words[1:3])
        self.assertIsNone(cues[i-2].cnf)
        self.assertEqual(cues[i-2].points, nye_countdown._laser_break())
        self.assertFalse({"GO WATCH THEM FOR A SEC", "GO HUG YOUR MATES", "IT'S THE NEW YEAR!"} & set(labels))
        soon, dark, recall, hit = cues[i+1:i+5]
        self.assertAlmostEqual(soon.at, 57.52)
        self.assertIsNone(soon.cnf)
        self.assertLess(max(abs(p[1]) for p in soon.points), 50)     # tiny
        self.assertEqual(dark.kind, show.BLACKOUT)
        self.assertAlmostEqual(dark.at, 57.52 + 2 * eagle_rock.BAR)
        self.assertEqual(recall.label, "ok back here")
        self.assertIsNone(recall.cnf)
        self.assertAlmostEqual(hit.at - recall.at, 2.2)
        self.assertAlmostEqual(hit.at - recall.send_start, 3, delta=.05)
        self.assertAlmostEqual(recall.send_start - dark.at, 14.31, places=2)
        setup = labels.index("ITS 2027,")
        visuals = cues[i+4:setup]
        # The sunburst, one violet sheet held for two bars in the fresh haze, then the bloom.
        self.assertEqual(len(visuals), 3)
        for bar, cue in zip((0, 1, 3), visuals):
            self.assertTrue(show.is_program(cue))
            self.assertAlmostEqual(cue.at, 77.59 + bar * eagle_rock.BAR)
        self.assertAlmostEqual(cues[setup].at, 84.19)
        self.assertAlmostEqual(cues[setup + 1].at, 87.64)
        self.assertEqual(cues[setup + 1].points, nye_countdown._gym())
        from shows import motion as m
        scenes = self.scenes[id(hit)]
        self.assertEqual((scenes[1].picture, scenes[1].channels["color"]), (m.SUN, m.WHITE))
        self.assertEqual(sum(s.channels["color"] == m.WHITE for s in scenes[1:]), 1)
        self.assertEqual(labels[labels.index("YEAH BOI")+1:-1],
                         ["Eyes front: hexagon tunnel", "The room falls away"])
        self.assertGreaterEqual(cues[-2].send_start - cues[-3].at, 5)
        self.assertFalse(any("YOUR TURN" in label or "OI!" in label for label in labels))
        self.assertEqual(cues[-2].kind, show.BLACKOUT)
        self.assertEqual([(s.group, s.picture) for c in cues for s in self.scenes.get(id(c), [])
                          if s.group.startswith("animation")], [("animation_a", 12), ("animation_a", 46)])

    def test_invitation_lands_at_start_of_silence_then_clears_for_one_minute(self):
        first = self.at(-eagle_rock.DROP - 15)[0]
        i = self.cues.index(first)
        cards = self.cues[i:i + 3]
        self.assertEqual(" ".join(c.label for c in cards), "GATHER ROUND. NYE COUNTDOWN SHOW INCOMING.")
        for j, card in enumerate(cards):
            self.assertIsNone(card.cnf)
            self.assertGreaterEqual(self.cues[i + j + 1].send_start - card.at, 2)
        self.assertEqual(self.cues[i + 3].kind, show.BLACKOUT)
        self.assertEqual(self.cues[i + 4].at, -60)

    def test_last_minute_counts_three_seconds_then_rejoins_the_vocal(self):
        i = self.cues.index(self.at(-60)[0])
        ticks = self.cues[i:i + 4]
        self.assertEqual([(c.at, c.label) for c in ticks],
                         [(-60, "1:00"), (-59, "0:59"), (-58, "0:58"), (-57, "0:57")])
        for tick, following in zip(ticks, self.cues[i + 1:i + 5]):
            self.assertIsNone(tick.cnf)
            self.assertGreaterEqual(following.send_start - tick.at, .45)
            self.assertEqual(tick.points, nye_countdown.minute_marker(1) if tick.at == -60
                             else nye_countdown.marker(tick.label))
        self.assertEqual(self.cues[i + 4].label, "Vocal chop · first cut")
        self.assertAlmostEqual(self.cues[i + 5].at + eagle_rock.DROP, 4.20)

    def test_year_then_small_italic_reply(self):
        i = next(i for i, c in enumerate(self.cues) if c.label == "2026!")
        year, aside = self.cues[i:i + 2]
        self.assertEqual(year.points, nye_countdown.words("2026!", "white", 230))
        self.assertEqual(aside.label, "not for long")
        self.assertLess(aside.at, -60)
        self.assertGreater(aside.send_start - year.at, 2)
        self.assertIsNone(aside.cnf)
        upright = nye_countdown.words("not for long", "cyan", 51)
        self.assertEqual(aside.points, [[round(x + .25 * y), y, c, k] for x, y, c, k in upright])

    def test_signature_keeps_both_lines_of_the_event_name(self):
        with mock.patch.object(brand, "PARTY_NAME", "SAM'S NYE FLAT PARTY"), \
                mock.patch.object(brand, "fine_words", wraps=brand.fine_words) as lettering:
            points = brand.lockup()
            self.assertEqual([call.args[0] for call in lettering.call_args_list], ["SAM'S NYE", "FLAT PARTY"])
            self.assertLessEqual(len(points), art.DRAW_POINT_BUDGET)
        self.assertIn(brand.lockup("white", "yellow"), [c.points for c in self.cues])

    def test_small_print_follows_ai_and_finishes_before_the_encore(self):
        labels = [c.label for c in self.cues]
        start = labels.index("& chatjippity") + 1
        credit = self.cues[start - 1]
        self.assertEqual(credit.points, nye_countdown._chatgpt_credit())
        self.assertLessEqual(len(credit.points), art.DRAW_POINT_BUDGET)
        self.assertGreaterEqual(self.cues[start].send_start - credit.at, 2)
        self.assertEqual(" ".join(labels[start:start + 2]), "(strongly prompted & many tokens spent...)")
        self.assertEqual(self.cues[start + 2].kind, show.BLACKOUT)
        for i in range(start, start + 2):
            c = self.cues[i]
            self.assertIsNone(c.cnf)
            self.assertLess(max(abs(p[1]) for p in c.points), 115)
            self.assertGreaterEqual(self.cues[i + 1].send_start - c.at, 2)

    def test_official_lettering_uses_the_full_width(self):
        if nye_countdown._claude_svg("claude-wordmark.svg"):
            xs = [p[0] for p in nye_countdown.claude_wordmark()]
            self.assertGreater(max(xs) - min(xs), 650)
            self.assertAlmostEqual(min(xs) + max(xs), 0, delta=3)

    def test_chip_flip_then_readable_collection_reminder(self):
        labels = [c.label for c in self.cues]
        i = labels.index("Chip · gold flip")
        self.assertGreaterEqual(self.cues[i].cnf[8], 128)
        self.assertEqual(labels[i+1:i+4],
                         ["Chip · 2027 reverse", "MAKE SURE YOU'VE COLLECTED", "YOUR TRINKET CHIP"])
        self.assertEqual([p for p in self.cues[i+3].points if 60 < p[1] < 200],
                         nye_countdown.fine_words("TRINKET", "green", 106, "Futural", 76, y=128))
        for j in (i+2, i+3):
            self.assertIsNone(self.cues[j].cnf)
            self.assertGreaterEqual(self.cues[j+1].send_start - self.cues[j].at, 2)
            self.assertEqual({c for _, y, c, _ in self.cues[j].points if c and (j == i+2 or y > -100)},
                             {art.COLORS["green"]})
        self.assertEqual({c for _, y, c, _ in self.cues[i+3].points if c and y < -100},
                         {art.COLORS["green"], art.COLORS["yellow"]})

    def test_drum_break_builds_into_shout_and_jump(self):
        labels = [c.label for c in self.cues]
        wide = labels.index("Dance floor · wide")
        jump = labels.index("Dance floor · jump")
        self.assertEqual(labels[wide - 1], "Calendar countdown")
        left, right, rebound, roll, shout = self.cues[jump-5:jump]
        self.assertEqual([round(c.at + eagle_rock.DROP, 2) for c in (left, right, rebound, roll, shout)],
                         [197.75, 198.78, 199.79, 200.51, 202.13])   # shows as the shout starts, 202.33
        self.assertEqual(shout.label, "WOOOO")
        self.assertNotEqual(left.points, right.points)
        self.assertTrue(rebound.cnf[5])
        scenes = self.scenes[id(roll)]
        self.assertEqual(len(scenes), 8)
        self.assertTrue(all(s.group == "arcs" and s.channels["color"] != choreo.WHITE for s in scenes))
        self.assertGreater(shout.send_start - roll.at, sum(s.seconds for s in scenes[:-1]))
        self.assertNotEqual(self.cues[wide].points, self.cues[jump].points)
        for i in (wide, jump):
            cue = self.cues[i]
            self.assertGreaterEqual(self.cues[i + 1].send_start - cue.at, 1)
            self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
            self.assertGreaterEqual(len({p[2] for p in cue.points} - {0}), 4)

    def test_a_frog_sits_beside_the_second_name(self):
        guests = (("TAYLOR 🐍", "ROBIN 🐸"), ("SAM", "IVY"), "LOUISE")
        with mock.patch.object(settings, "NYE_THANKS", guests):
            score = show.build(nye_countdown.cues())
        i = next(i for i, c in enumerate(score) if c.label == "TAYLOR & ROBIN")
        cue = score[i]
        self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
        self.assertLessEqual(art.frame_bounds(cue.points), art.PROJECTOR_LIMIT)
        self.assertGreaterEqual(cue.send_start - score[i - 1].at, 2)
        self.assertGreaterEqual(score[i + 1].send_start - cue.at, 1.9)
        green = [(x, y) for x, y, c, _ in cue.points if c == art.COLORS["green"]]
        self.assertTrue(any(y > 0 for _, y in green) and any(y < 0 for _, y in green))     # one per line
        self.assertGreater(min(x for x, _ in green), max(x for x, _, c, _ in cue.points if c == art.COLORS["cyan"]))

    def test_prep_snake_is_drawn_beside_the_first_name_only(self):
        guests = (("TAYLOR 🐍", "ROBIN"), ("SAM", "IVY"), "LOUISE")
        with mock.patch.object(settings, "NYE_THANKS", guests):
            score = show.build(nye_countdown.cues())
        i = next(i for i, c in enumerate(score) if c.label == "TAYLOR & ROBIN")
        cue = score[i]
        self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
        self.assertGreaterEqual(cue.send_start - score[i - 1].at, 2)
        self.assertGreaterEqual(score[i + 1].send_start - cue.at, 2)
        for color in ("green", "yellow", "red"):
            marks = [(x, y) for x, y, c, _ in cue.points if c == art.COLORS[color]]
            self.assertTrue(marks)
            self.assertTrue(all(x > 150 and y > 0 for x, y in marks))
        self.assertEqual([p for p in cue.points if p[1] < 0],
                         nye_countdown.fine_words("& ROBIN", "cyan", 103, "Futural", 76, y=-100))

    @mock.patch.object(settings, "NYE_SAFARI", False)
    def test_personal_thanks_hold_and_return_to_the_same_handover(self):
        guests = (("TAYLOR", "JOEL"), ("CHARLIE", "ROBIN"), "LOUISE")
        with mock.patch.object(settings, "NYE_THANKS", guests):
            score = show.build(nye_countdown.cues())
        labels = [c.label for c in score]
        start = labels.index("SPECIAL THANKS TO")
        self.assertEqual(labels[start + 1:start + 6],
                         ["TAYLOR & JOEL", "FOR HELPING PREP", "CHARLIE & ROBIN",
                          "DJING · twin decks", "AND LOUISE · heart"])
        self.assertLess(labels.index("Encore · gold pinwheel"), start)
        self.assertEqual(labels[start + 6], "Fireworks · heart burst")
        for i in range(start, start + 6):
            cue = score[i]
            self.assertIsNone(cue.cnf)
            self.assertGreaterEqual(score[i + 1].send_start - cue.at, 2, cue.label)
            self.assertLessEqual(len(cue.points), art.DRAW_POINT_BUDGET)
        dj = score[start + 3].points
        self.assertEqual({c for _, y, c, _ in dj if y > 60 and c}, {art.COLORS["cyan"]})
        self.assertEqual({c for _, y, c, _ in dj if abs(y) <= 60 and c}, {art.COLORS["white"]})
        self.assertEqual({c for _, y, c, _ in dj if y < -60 and c}, {art.COLORS["yellow"]})
        self.assertEqual(score[start + 4].points, nye_countdown._decks())
        self.assertEqual([p for p in score[start + 5].points if 0 < p[1] < 165],
                         nye_countdown.fine_words("LOUISE", "purple", 124, "Futural", 94, y=76))
        self.assertIn(art.COLORS["red"], {p[2] for p in score[start + 5].points if p[1] < 0})
        with mock.patch.object(settings, "NYE_THANKS", None):
            public = show.build(nye_countdown.cues())
        self.assertNotIn("SPECIAL THANKS TO", [c.label for c in public])
        self.assertEqual([(c.at, c.label) for c in score[-7:]], [(c.at, c.label) for c in public[-7:]])

    @mock.patch.object(settings, "NYE_SAFARI", False)
    def test_last_thanks_uses_blue_svg_and_keeps_the_title_on_time(self):
        import tempfile
        from pathlib import Path

        guests = (("TAYLOR", "JOEL"), ("CHARLIE", "ROBIN"), "LOUISE", "AUNTY MAY")
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(settings, "NYE_THANKS", guests), \
                mock.patch.object(nye_countdown, "PRIVATE_LOGOS", Path(tmp)):
            plain = nye_countdown._funding_credit(0, guests[-1])
            self.assertEqual(plain.points, nye_countdown.words(guests[-1], "white", 115))
            (Path(tmp) / "funder.svg").write_text(
                '<svg viewBox="0 0 100 100"><path d="M0 0 L100 0 L50 100 Z" fill="white"/></svg>')
            score = show.build(nye_countdown.cues())
        i = next(i for i, c in enumerate(score) if c.label == guests[-1])
        self.assertEqual(score[i - 1].label, "BIG THANKS TO")
        self.assertEqual(score[i + 1].label, "FOR FUNDING DA PARTY")
        self.assertEqual(score[i + 2].label, "Fireworks · skyline reprise")
        self.assertEqual({c for _, y, c, _ in score[i].points if y > -110 and c}, {art.COLORS["blue"]})
        self.assertEqual({c for _, y, c, _ in score[i].points if y < -110 and c}, {art.COLORS["white"]})
        self.assertGreaterEqual(score[i + 1].send_start - score[i].at, 3)
        for j in (i - 2, i - 1, i + 1):
            self.assertGreaterEqual(score[j + 1].send_start - score[j].at, 2)
        self.assertAlmostEqual(score[-3].at, 247.29)
        self.assertEqual(score[-3].label, nye_countdown.PARTY_NAME)

    @mock.patch.object(settings, "NYE_SAFARI", True)
    def test_safari_thanks_before_party_signature(self):
        guests = (("TAYLOR", "JOEL"), ("CHARLIE", "ROBIN"), "LOUISE", "AUNTY MAY")
        for names in (None, guests[:3], guests):
            with self.subTest(names=names), mock.patch.object(settings, "NYE_THANKS", names):
                score = show.build(nye_countdown.cues())
                cards = score[-6:-3]
                self.assertEqual([c.label for c in cards],
                                 ["AND ALL OF YOU", "FOR SAFARI COSTUME EFFORTS", "Safari · lion and paw prints"])
                if names == guests:
                    self.assertEqual([c.label for c in score[-10:-6]],
                                     ["AND LOUISE · heart", "BIG THANKS TO", guests[-1], "FOR FUNDING DA PARTY"])
                    self.assertNotIn("Fireworks · heart burst", [c.label for c in score])
                    for card, following in zip(score[-10:-6], score[-9:-5]):
                        minimum = 3 if card.label == guests[-1] else 2
                        self.assertGreaterEqual(following.send_start - card.at, minimum, card.label)
                for card, following in zip(cards, score[-5:-2]):
                    self.assertGreaterEqual(following.send_start - card.at, 2)
                    self.assertLessEqual(len(card.points), art.DRAW_POINT_BUDGET)
                title = nye_countdown._safari_title()
                self.assertEqual(cards[1].points,
                                 nye_countdown._safari_caption("FOR", "white", 160, 11) + title +
                                 nye_countdown._safari_caption("COSTUME EFFORTS", "green", -148, 7.25))
                self.assertGreaterEqual(cards[2].send_start - cards[1].at, 2.6)
                self.assertIsNone(cards[1].cnf)
                self.assertNotIn("OUTFIT EFFORT", [c.label for c in score])
                self.assertGreater(max(x for x, *_ in title) - min(x for x, *_ in title), 600)
                self.assertAlmostEqual(score[-3].at, 247.29)
                self.assertEqual(score[-3].label, nye_countdown.PARTY_NAME)

    def test_gratitude_closes_on_the_music(self):
        from shows.night import COUNTDOWN_END
        labels = [c.label for c in self.cues]
        i = labels.index("YOU MADE IT ANOTHER YEAR")
        self.assertEqual(self.cues[i].at, 16)
        self.assertEqual(labels[i + 1], "ALHUMDILLAH")
        self.assertEqual(labels.count("ALHUMDILLAH"), 1)
        for j in (i, i + 1):
            self.assertGreaterEqual(self.cues[j + 1].send_start - self.cues[j].at, 2)
        self.assertTrue(60 < self.cues[labels.index("YEAH BOI")].at < 100)
        self.assertEqual(labels[-2], "THANKS FOR CELEBRATING HERE")
        self.assertFalse(set(labels) & {"LEAVE GOOD FEEDBACK", "TO YOUR HOST", "IF YOU ENJOYED"})
        here = [p for p in self.cues[-2].points if p[1] < -90]
        self.assertEqual(here, nye_countdown.fine_words("HERE", "cyan", 115, "Futural", 31, y=-154))
        self.assertGreater(self.cues[-1].send_start - self.cues[-2].at, 5)
        self.assertEqual(self.cues[-1].kind, show.BLACKOUT)
        self.assertLess(self.cues[-1].at, COUNTDOWN_END)


class ReelTest(unittest.TestCase):
    def test_lists_keep_the_pulse(self):
        """Every beat-locked list is a whole number of bars, in tenths, and each beat starts on the half-second."""
        for name, (build, *_rest) in reel.SEQUENCES.items():
            scenes = build()
            self.assertLessEqual(len(scenes), MAX_SCENES, name)
            if name == "star_burst":         # a one-shot: one beat of growth, then beats
                continue
            order = scenes[1:] + scenes[:1]  # as played
            self.assertAlmostEqual(sum(s.seconds for s in order) % reel.BAR, 0, places=6, msg=name)
            t = 0.0
            for s in order:
                self.assertIn(round(t % reel.BEAT, 6), (0.0, 0.2), f"{name}: a step starts off the grid at {t}")
                t += s.seconds

    def test_restrained_looks_use_only_verified_cool_colours(self):
        for name, (build, _energy, tags, _note) in reel.SEQUENCES.items():
            if "reserved" not in tags:
                self.assertLessEqual({s.channels["color"] for s in build()}, COOL_PROGRAM, name)

    def test_frames_are_mirror_symmetric_and_cheap(self):
        for name in ("lattice", "lattice_dense", "curtain", "gate", "arcs", "radial_star"):
            points = reel.LOOKS[name][0]()
            self.assertLessEqual(len(points), 40, name)
            lit = {(p[0], p[1]) for p in points}
            self.assertEqual(lit, {(-x, y) for x, y in lit}, name)

    def test_the_midnight_star_is_eight_points(self):
        self.assertEqual(len(reel.star(8)), 8)

    def test_wall_show_keeps_the_mark_first_and_solid(self):
        for step in reel.wall_show():
            self.assertLessEqual(len(step.points), 120, step.label)   # ~100 points sits solid; 150 flickers
            self.assertEqual(step.points[:10], reel._mark()[:10], step.label)


if __name__ == "__main__":
    unittest.main()
