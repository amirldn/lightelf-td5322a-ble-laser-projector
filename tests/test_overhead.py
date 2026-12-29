"""With a cut-off in the calibration, nothing the shows send can light the wall below it."""

import asyncio
import unittest

from lightelf import live, overhead, show
from lightelf.calibration import Calibration
from lightelf.program import Scene, enter_command, scenes_command
from lightelf.protocol import block_payload, draw_points_command, parse_draw_block, power_command, query_command
from tools.render_video import frame_lines

ROOM = Calibration(size=50, x=1, y=179, rotate=-2.2, scale=0.61, keystone_v=-0.016, keystone_h=-0.032, crop_bottom=-41)


def decode(command):
    """(points, cnf) of a drawing as the projector gets it."""
    data = bytes.fromhex(block_payload(command, "F0F1F2F3", "F4F5F6F7"))
    signed = lambda hi, lo: ((hi << 8 | lo) & 0x7FFF) * (-1 if hi & 0x80 else 1)
    n = data[16] << 8 | data[17]
    rows = [data[18 + 5 * i:23 + 5 * i] for i in range(n)]
    return [[signed(r[0], r[1]), signed(r[2], r[3]), r[4] >> 4, 0] for r in rows], list(data[:13])


def lowest(command, seconds=6.0):
    points, cnf = decode(command)
    return min((min(a[1], a[3]) for k in range(int(seconds * 20)) for a in frame_lines(points, cnf, k / 20)), default=999)


BAR = draw_points_command([[-100, 300, 0, 0], [100, 300, 7, 0]], cnf_values=[0] * 13, cmd_new_type=False)


def bar(**cnf):
    values = [0] * 13
    for key, value in cnf.items():
        values[int(key[1:])] = value
    return draw_points_command([[-100, 300, 0, 0], [100, 300, 7, 0]], cnf_values=values, cmd_new_type=False)


class Above(unittest.TestCase):
    def test_the_decoder_reads_what_was_drawn(self):
        points, _ = decode(draw_points_command([[-100, -300, 0, 0], [100, 300, 7, 0]], cmd_new_type=False))
        self.assertEqual([p[:3] for p in points], [[-100, -300, 0], [100, 300, 7]])

    def test_no_cut_off_changes_nothing(self):
        guard = overhead.Guard(Calibration(size=50, y=40))
        for command in (bar(_6=150), scenes_command([Scene("lines", 40)]), enter_command()):
            self.assertEqual(guard.commands(command), [command])

    def test_motions_that_dip_are_swapped_and_the_rest_kept(self):
        guard = overhead.Guard(ROOM)
        for dips in (dict(_6=150), dict(_7=190), dict(_10=170), dict(_6=200, _11=60), dict(_7=170, _8=170)):
            self.assertLess(lowest(bar(**dips)), -41, dips)
            [safe] = guard.commands(bar(**dips))
            self.assertGreaterEqual(lowest(safe), -41, dips)
            self.assertTrue(any(decode(safe)[1]), "it still moves")
        for fine in (dict(_8=160), dict(_11=120), dict(_5=110), {}):
            self.assertEqual(guard.commands(bar(**fine)), [bar(**fine)])

    def test_a_line_above_the_middle_allows_no_shrinking(self):
        [safe] = overhead.Guard(Calibration(crop_bottom=100)).commands(bar(_5=30))
        self.assertGreaterEqual(lowest(safe), 100)

    def test_built_in_graphics_become_drawings_above_the_line(self):
        guard = overhead.Guard(ROOM)
        for count in (1, 3, 8, 20):
            for _ in range(30):
                scenes = [Scene("lines", i, .3, {"color": 16}) for i in range(count)]
                [safe] = guard.commands(scenes_command(scenes))
                self.assertGreaterEqual(lowest(safe), -41)
                self.assertEqual({p[2] for p in decode(safe)[0]}, {0, 1})          # the list's own red
                self.assertLessEqual(parse_draw_block(safe).point_count, 160)
                late = show.command_seconds(safe) - show.command_seconds(scenes_command(scenes))
                self.assertLess(late, .1 if count < 4 else .001)
        self.assertEqual(guard.commands(enter_command()), [])

    def test_effect_families_become_drawings_too(self):
        cue = show.builtin(0, "x", "line", 3)
        guard = overhead.Guard(ROOM)
        for command in cue.commands:
            for safe in guard.commands(command):
                if safe.startswith("F0F1F2F3"):
                    self.assertGreaterEqual(lowest(safe), -41)
                self.assertFalse(safe.startswith("C0C1C2C3"))

    def test_power_and_questions_pass(self):
        guard = overhead.Guard(ROOM)
        for command in (power_command(False, cmd_new_type=False), query_command([1, 2, 3, 4])):
            self.assertEqual(guard.commands(command), [command])

    def test_the_bluetooth_link_sends_through_it(self):
        class Client:
            sent = []

            async def send(self, command):
                self.sent.append(command)

        link = live.BleLink("x")
        link.client, link.guard = Client(), overhead.Guard(ROOM)
        for command in show.program(0, "x", Scene("lines", 40)).commands:
            asyncio.run(link.send(command))
        self.assertEqual([c[:8] for c in Client.sent], ["F0F1F2F3"])


class Beams(unittest.TestCase):
    def test_every_family_keeps_to_its_points_and_moves_on_each_step(self):
        for family in overhead.FAMILIES:
            for n in (12, 20, 31, 45, 60, 80):
                shapes = [overhead.beams(family, step, n, (5, 3)) for step in range(8)]
                for points, motion in shapes:
                    self.assertLessEqual(len(points), n, family)
                    self.assertEqual(points[0][2], 0)
                    self.assertTrue(motion)
                self.assertTrue(all(a[0] != b[0] for a, b in zip(shapes, shapes[1:])), family)

    def show(self):
        looks = [show.frame(0, "word", [[0, 0, 0, 0], [50, 90, 7, 0]]),
                 show.program(1.5, "beams: weave", [Scene("lines", i, .3, {"color": 16}) for i in range(8)]),
                 show.program(6.0, "beams: weave", [Scene("lines", i, .3, {"color": 48}) for i in range(8)]),
                 show.program(6.9, "beams: iris", Scene("lines", 3)),
                 show.frame(9, "next word", [[0, 0, 0, 0], [50, 90, 7, 0]])]
        return show.build(show.chain(looks))

    def test_a_built_in_look_becomes_a_run_of_beams_on_the_beat(self):
        cues = self.show()
        out = overhead.enrich(cues, 120, ROOM)
        self.assertFalse([c for c in out if show.is_program(c)])
        self.assertTrue({c.at for c in cues} <= {c.at for c in out})                    # nothing timed has moved
        first = [c for c in out if 1.5 <= c.at < 6]
        self.assertGreaterEqual(len(first), 4)
        self.assertTrue(all(abs((c.at - 1.5) / .5 - round((c.at - 1.5) / .5)) < 1e-6 for c in first))
        for a, b in zip(out, out[1:]):
            self.assertGreaterEqual(b.send_start - a.at - show.COMMAND_GAP_SECONDS, show.MIN_SLACK_SECONDS - 1e-6)
        families = [c.label.split("[")[1] for c in out if c.drawn_beams and c.at in (1.5, 6.0, 6.9)]
        self.assertTrue(all(a != b for a, b in zip(families, families[1:])))

    def test_a_look_with_hardly_any_time_to_send_still_fits(self):
        word = show.frame(1, "word", [[0, 0, 0, 0], [50, 90, 7, 0]])
        out = overhead.enrich(show.build([word, show.program(1.93, "beams: star", Scene("lines", 3))]), 120, ROOM)
        self.assertGreaterEqual(out[1].send_start - 1 - show.COMMAND_GAP_SECONDS, show.MIN_SLACK_SECONDS)

    def test_a_room_with_no_cut_off_keeps_its_show(self):
        cues = self.show()
        self.assertIs(overhead.enrich(cues, 120, Calibration()), cues)


if __name__ == "__main__":
    unittest.main()
