"""The operator keys stay on screen while the log scrolls. Runs against a small stand-in for a terminal window."""

from __future__ import annotations

import io
import os
import re
import unittest

from tools.keybar import KEYS, MIN_ROWS, KeyBar


class Window(io.StringIO):
    """Just enough of a terminal: text, newlines, cursor moves, save/restore, clear, and a scroll region."""

    def __init__(self, columns=80, lines=20):
        super().__init__()
        self.size = os.terminal_size((columns, lines))
        self.rows, self.history = [""] * lines, []
        self.row, self.col, self.bottom, self.saved = 0, 0, lines, (0, 0)

    def write(self, text):
        for code in re.findall(r"\033\[[\d;]*[A-Za-z]|\033[78]|\n|[^\033\n]+", text):
            if code == "\n":
                self.col = 0
                if self.row == self.bottom - 1:
                    self.history.append(self.rows.pop(0))
                    self.rows.insert(self.bottom - 1, "")
                else:
                    self.row = min(self.row + 1, self.size.lines - 1)
            elif code == "\0337":
                self.saved = (self.row, self.col)
            elif code == "\0338":
                self.row, self.col = self.saved
            elif code.endswith("r"):
                self.bottom = int(code[2:-1].split(";")[1]) if code != "\033[r" else self.size.lines
                self.row = self.col = 0
            elif code.endswith("H"):
                self.row, self.col = (int(n) - 1 for n in code[2:-1].split(";"))
            elif code == "\033[J":
                self.rows[self.row:] = [""] * (self.size.lines - self.row)
            elif not code.startswith("\033"):
                line = self.rows[self.row].ljust(self.col)
                self.rows[self.row] = line[:self.col] + code + line[self.col + len(code):]
                self.col += len(code)


class WindowBar(KeyBar):
    def _terminal(self):
        return self.out.size


class KeyBarTests(unittest.TestCase):
    def pinned(self, window):
        return [row.strip() for row in window.rows[-len(KEYS):]]

    def test_the_keys_stay_put_and_no_log_line_is_lost(self):
        window = Window()
        bar = WindowBar(window)
        for n in range(100):
            bar.print(f"line {n}")
            self.assertEqual(self.pinned(window), list(KEYS))
        shown = window.history + window.rows[:-len(KEYS)]
        self.assertEqual([row for row in shown if row], [f"line {n}" for n in range(100)])

    def test_a_cleared_or_resized_window_gets_them_back(self):
        window = Window()
        bar = WindowBar(window)
        bar.print("one")
        window.rows = [""] * 20
        bar.print("two")
        self.assertEqual(self.pinned(window), list(KEYS))
        window.size, window.rows = os.terminal_size((80, 30)), window.rows + [""] * 10
        bar.print("three")
        self.assertEqual(self.pinned(window), list(KEYS))
        self.assertEqual(window.bottom, 30 - len(KEYS))

    def test_closing_gives_the_window_back(self):
        window = Window()
        bar = WindowBar(window)
        bar.print("one")
        bar.close()
        self.assertEqual((window.bottom, self.pinned(window)), (20, [""] * len(KEYS)))

    def test_a_tiny_window_and_a_file_get_only_the_log(self):
        tiny = Window(lines=MIN_ROWS - 1)
        WindowBar(tiny).print("one")
        self.assertEqual(tiny.rows[0], "one")
        self.assertFalse(any(tiny.rows[1:]))
        out = io.StringIO()
        KeyBar(out).print("one")
        self.assertEqual(out.getvalue(), "one\n")

    def test_every_key_fits_a_standard_window(self):
        self.assertTrue(all(len(text) < 80 for text in KEYS), [len(text) for text in KEYS])


if __name__ == "__main__":
    unittest.main()
