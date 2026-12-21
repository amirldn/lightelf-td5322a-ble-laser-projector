"""A Program list must open on the look it was written to open on, whatever was playing before it."""

import unittest

from lightelf import show
from lightelf.program import MAX_SCENES, Scene
from shows import songs


def slot_seconds(command: str) -> list[float]:
    """The step lengths of an encoded scene list."""
    count = int(command[8:10], 16) & 127
    return [int(command[12 + 32 * k + 26:12 + 32 * k + 28], 16) / 10 for k in range(count)]


def slot_looks(command: str) -> list[str]:
    count = int(command[8:10], 16) & 127
    return [command[12 + 32 * k:12 + 32 * k + 26] for k in range(count)]


def steps(count: int, seconds: float = .2) -> list[Scene]:
    return [Scene("lines", i, seconds) for i in range(count)]


class ListOpeningTests(unittest.TestCase):
    def test_long_slot_one_keeps_a_tenth_and_the_loop_is_unchanged(self):
        hold = Scene("arcs", 32, 8.0, {"color": 80})
        out = show.opens_on_time([hold, *steps(3)])
        self.assertEqual(out[0].seconds, .1)
        self.assertEqual(out[1:4], steps(3))
        self.assertEqual((out[4].picture, out[4].seconds), (32, 7.9))
        self.assertAlmostEqual(sum(s.seconds for s in out), 8.6)

    def test_short_or_single_lists_are_left_alone(self):
        for scenes in ([Scene("arcs", 32, 25.5)], steps(4, .4)):
            self.assertIs(show.opens_on_time(scenes), scenes)

    def test_full_one_shot_gives_up_its_last_short_step(self):
        out = show.opens_on_time([Scene("arcs", 32, 25.5), *steps(MAX_SCENES - 1)])
        self.assertEqual(len(out), MAX_SCENES)
        self.assertEqual((out[0].seconds, out[-1].picture, out[-1].seconds), (.1, 32, 25.4))
        self.assertEqual(out[1:-1], steps(MAX_SCENES - 1)[:-1])

    def test_the_split_happens_only_when_there_is_time_to_send_it(self):
        def second(at):
            cues = show.chain([show.program(5, "first", steps(2)),
                               show.program(at, "second", [Scene("arcs", 32, 2.0), *steps(5)])])
            return show.build(cues)[1]
        unsplit = show.program(0, "second", [Scene("arcs", 32, 2.0), *steps(5)]).commands[:1]
        tight = 5 + show.COMMAND_GAP_SECONDS + show.cue_seconds(unsplit) + show.SPLIT_SLACK_SECONDS - .001
        self.assertEqual(second(tight).commands, unsplit)
        self.assertEqual(slot_seconds(second(tight + .1).commands[0]), [.1, .2, .2, .2, .2, .2, 1.9])

    def test_no_song_show_opens_a_list_on_a_long_wrong_look(self):
        for name in songs.SONGS:
            for label, late in late_openings(show.build(songs.load(name).cues())):
                self.assertLess(late, .55, f"{name}: {label}")


def late_openings(cues):
    """(label, seconds slot one stays up) per list, with a step timer that new lists and drawings don't reset."""
    slots, index, began, playing = [], 0, cues[0].at - 60, False
    for cue in cues:
        while playing and cue.at - began >= slots[index] - 1e-6:
            began, index = began + slots[index], (index + 1) % len(slots)
        playing = show.is_program(cue)
        if not playing:
            continue
        slots, index = slot_seconds(cue.commands[0]), 0
        wait, looks = max(0, slots[0] - (cue.at - began)), slot_looks(cue.commands[0])
        if len(slots) > 1:
            yield cue.label, wait if looks[0] != looks[1] else 0
            if not wait:
                index, began = 1, cue.at


if __name__ == "__main__":
    unittest.main()
