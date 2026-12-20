"""The VOGUE show (shows/tracks/vogue.py): it must fit the projector, stay on the song's measured grid, never sit
still, put ONE whole frame on the wall for every moment that has to be seen (nothing timed by waits inside a
frame, no size pulse on a frame that is gone within a bar and a half), give every sung line a picture on its first
word, keep the rainbow for the last drop, keep words it should not show off the wall, and thank the artists. The
lyric tests use neutral placeholder text shaped like the pasted lyrics page (no section headers; asides in
brackets): the song's words are not in this repo."""

import re
import unittest

from lightelf import art, show
from shows import motion
from shows.tracks import vogue

NATO = ("alpha bravo charlie delta foxtrot golf hotel india juliet kilo lima mike november oscar papa quebec romeo sierra "
        "tango uniform victor whiskey xray yankee zulu").split()
LINES_ON_PAGE = 51
ASIDE_LINES = {17, 20, 21, 22, 26, 27, 42, 44}        # the page's lines that carry a bracketed aside (0-based)


def line(n: int, aside: bool = False, words: int = 5) -> str:
    """Placeholder line n: `words` words, so a test can tell the lines apart."""
    text = " ".join(NATO[(n * 3 + i * 7) % len(NATO)] for i in range(words)).capitalize()
    return text + (" (Hup hup)" if aside else "")


PAGE = "\n".join(["# a pasted page", ""] + [line(n, n in ASIDE_LINES) for n in range(LINES_ON_PAGE)])
OURS = vogue.cues(lyrics="")               # the show with no lyrics file
SUNG = vogue.cues(lyrics=PAGE)             # the show with a page of lines
bar, BAR, BEAT = vogue.bar, vogue.BAR, vogue.BEAT
COLOURED = {"red", "yellow", "green", "cyan", "blue", "purple"}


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

    def test_every_send_keeps_a_little_slack(self):
        for cue in SUNG[1:]:
            self.assertGreaterEqual(cue.slack, 0.1 - 1e-6, cue.label)

    def test_nothing_was_left_out_for_want_of_time(self):
        self.assertEqual(vogue.score(PAGE).missed, [])
        self.assertEqual(vogue.score("").missed, [])

    def test_it_ends_dark_before_the_song_does(self):
        self.assertEqual(SUNG[-1].kind, show.BLACKOUT)
        self.assertLess(SUNG[-1].at, vogue.DURATION)

    def test_the_module_keeps_the_song_contract(self):
        for name in ("TITLE", "ARTIST", "AUDIO", "DURATION", "BPM", "BAR0", "BAR", "SECTIONS", "cues", "where", "slot_report"):
            self.assertTrue(hasattr(vogue, name), name)
        self.assertEqual(vogue.AUDIO, "music/vogue.mp3")

    def test_the_whole_page_finds_a_phrase(self):
        _, notes = vogue.slots(PAGE)
        self.assertEqual(notes, [])


class Grid(unittest.TestCase):
    def test_the_grid_is_the_one_measured_on_the_song(self):
        """129 BPM four-on-the-floor; the bass comes back on these bar lines."""
        self.assertAlmostEqual(vogue.BPM, 129.003)
        self.assertAlmostEqual(bar(0), 0.020, places=3)
        self.assertAlmostEqual(bar(9), 16.76, places=2)          # the hook: drums and bass
        self.assertAlmostEqual(bar(33), 61.41, places=2)         # drop 2
        self.assertAlmostEqual(bar(55), 102.34, places=2)        # the bass back in the bridge
        self.assertAlmostEqual(bar(93), 173.04, places=2)        # the last drop
        self.assertIn("RAINBOW", vogue.where(bar(93) + 0.1))

    def test_beams_land_on_the_grid(self):
        for cue in SUNG + OURS:
            if show.is_program(cue):
                tenths = (cue.at - vogue.BAR0) / (BEAT / 10)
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
    def test_every_look_moves_inside_itself(self):
        for cue in OURS + SUNG:
            if show.is_program(cue):
                self.assertTrue(motion.moves(cue.scenes), cue.label)
            elif cue.kind == show.FRAME:
                c = cue.cnf or [0] * 13
                self.assertTrue(c[5] or c[11] or any(v >= 128 for v in c[6:11]), cue.label)

    def test_nothing_holds_longer_than_two_bars(self):
        for cues in (OURS, SUNG):
            lit = [c for c in cues if c.kind != show.BLACKOUT]
            for a, b in zip(lit, lit[1:]):
                self.assertLessEqual(b.at - a.at, 2 * BAR + 0.01, a.label)

    def test_no_dark_hole_longer_than_a_second_except_before_a_hit(self):
        for cues in (OURS, SUNG):
            for a, b in zip(cues, cues[1:]):
                if a.kind == show.BLACKOUT and a is not cues[-1]:
                    self.assertLessEqual(b.send_start - a.at, 1.0 + 0.05, a.label)

    def test_the_drops_change_at_least_every_bar(self):
        for first, last in ((9, 16), (17, 24), (33, 47), (63, 86), (93, 94)):
            ats = [c.at for c in SUNG if bar(first) - 0.01 <= c.at <= bar(last + 1) + 0.01]
            for a, b in zip(ats, ats[1:]):
                self.assertLessEqual(b - a, 1.25 * BAR + 0.01, f"bars {first}-{last} at {a:.1f}s")

    def test_the_drops_land_out_of_the_dark(self):
        """The low-end strikes open from dark, except the first-word phone and its following answer."""
        patterns = {9: ("arcs", motion.STAR_RING), 33: ("lines", motion.DIAMOND),
                    71: ("arcs", motion.SUN), 93: ("lines", motion.PINWHEEL)}
        for n in vogue.DROPS:
            cue = next(c for c in SUNG if abs(c.at - bar(n)) < 0.02)
            before = SUNG[SUNG.index(cue) - 1]
            if n == 63:
                self.assertEqual(cue.kind, show.FRAME)
                self.assertEqual(cue.names, ("telephone",))
                answer = next(c for c in SUNG if abs(c.at - bar(n, vogue.PHONE_ANSWER_BEAT)) < 0.01)
                self.assertTrue(show.is_program(answer))
                self.assertEqual(answer.scenes[1].picture, motion.STAR8)
            else:
                self.assertTrue(show.is_program(cue), cue.label)
                self.assertEqual(before.kind, show.BLACKOUT, cue.label)
                self.assertEqual((cue.scenes[1].group, cue.scenes[1].picture), patterns[n])


class Words(unittest.TestCase):
    def test_every_sung_line_has_a_picture_whole_on_its_first_word(self):
        table = {s.role: s for s in vogue.slots(PAGE)[0]}
        landed = {}
        for cue in SUNG:
            if show.is_program(cue) and getattr(cue, "role", None):
                landed.setdefault(cue.role, []).append(cue.at)
            for onset, k, how in getattr(cue, "lands", []):
                out = cue.at - (len(cue.points) - 1 - k) / motion.WIRE
                self.assertLess(abs(out - onset), 0.1, cue.label)
                if getattr(cue, "role", None):
                    landed.setdefault(cue.role, []).append(onset)
        for role, slot in table.items():
            if slot.kind == "line":
                self.assertIn(role, landed, role)
                self.assertAlmostEqual(min(landed[role]), bar(slot.bar), delta=0.02, msg=role)

    def test_words_come_from_the_page_only(self):
        """Without a page, no frame carries a word but the show's own (the credits and the title)."""
        own = {vogue.WORD, " / ".join(vogue.CREDITS[1:]), vogue.CREDITS[0]}
        self.assertLessEqual({c.text for c in OURS if getattr(c, "text", None)}, own)
        sung = {c.text for c in SUNG if getattr(c, "text", None)} - own
        self.assertGreaterEqual(len(sung), 5)
        for w in sung:
            self.assertIn(w.lower(), PAGE.lower())

    def test_a_line_that_swears_keeps_all_its_words_off_the_wall(self):
        self.assertIsNone(vogue.key_word("alpha bravo damn"))
        self.assertIsNone(vogue.key_word("Damn charlie delta", -1))
        self.assertEqual(vogue.key_word("alpha bravo charlie"), "CHARLIE")

    def test_no_lyric_text_in_labels(self):
        page = {w for w in re.findall(r"[a-z]+", PAGE.lower()) if len(w) > 3}
        for cue in SUNG:
            self.assertFalse(page & set(re.findall(r"[a-z]+", cue.label.lower())), cue.label)

    def test_the_artists_are_thanked_then_the_title_shown(self):
        texts = [c.text for c in SUNG if getattr(c, "text", None)]
        self.assertEqual(texts[-3:], [vogue.CREDITS[0], " / ".join(vogue.CREDITS[1:]), vogue.WORD])


class Design(unittest.TestCase):
    def test_the_rainbow_waits_for_the_last_drop(self):
        peak = bar(vogue.PEAK) - 2.5
        for cue in SUNG:
            if cue.at >= peak:
                continue
            if cue.kind == show.FRAME:
                colours = {p[2] for p in cue.points if p[2]}
                self.assertLessEqual(len(colours), 3, cue.label)
            if show.is_program(cue):
                self.assertLessEqual(len({sc.channels.get("color") for sc in cue.scenes} - {None}), 3, cue.label)

    def test_the_rainbow_comes_at_the_last_drop(self):
        hit = next(c for c in SUNG if c.kind == show.FRAME and bar(vogue.PEAK) < c.at < bar(vogue.PEAK + 1))
        self.assertGreaterEqual(len({p[2] for p in hit.points if p[2]}), 6)

    def test_the_mirror_ball_returns_bigger_each_time(self):
        balls = [c for c in SUNG if c.kind == show.FRAME and "MIRROR BALL" in c.label]
        self.assertGreaterEqual(len(balls), 6)
        for n in (9, 33, 55, 71, 93, 99):
            self.assertTrue(any(bar(n) - 0.02 <= c.at < bar(n + 2) for c in balls), n)
        counts = {"twelve": 12, "sixteen": 16, "twenty-four": 24, "thirty": 30}
        rays = [counts[w] for c in balls for w in counts if f"{w} beams" in c.label]
        self.assertEqual(rays, [12, 16, 24, 30])
        self.assertEqual(sum(len({p[2] for p in c.points if p[2]}) >= 6 for c in balls), 2)      # rainbow: the peak and the title

    def test_the_telephone_is_picked_up_at_the_end(self):
        picked = [c for c in SUNG if "PICKED UP" in c.label]
        self.assertEqual(len(picked), 1)
        self.assertGreater(picked[0].at, bar(90))

    def test_the_new_pictures_are_in_the_shared_kit(self):
        from shows import icons
        for name in vogue.PICTURES:
            self.assertIn(name, icons.ICONS)
            for k in range(icons.ICONS[name].steps):
                points = icons.icon(name, k, size=280)
                self.assertLessEqual(len(points), 70, name)
                self.assertLessEqual(art.frame_bounds(points), 340, name)


if __name__ == "__main__":
    unittest.main()
