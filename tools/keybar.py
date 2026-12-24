"""The operator keys, pinned to the bottom rows of the Terminal while the night runs. The log scrolls above them.

It limits scrolling to the rows above the bar, so the log still goes into the window's scrollback. When the output
isn't a terminal it does nothing, and a failure here never reaches the night.
"""

from __future__ import annotations

import os
import sys

KEYS = (
    "! LASER OFF   r resume   p dark   n next   h hold   b go big   (then Return)",
    "e 1-5 energy   f haze|shapes|logo|auto   s SCENE   m TEXT message",
    "lat 0.08 sound delay   sig on|off   music on|off   Countdown: only ! and r",
)
MIN_ROWS = len(KEYS) + 5      # in a smaller window the log needs the room more


class KeyBar:
    def __init__(self, out=None, keys=KEYS) -> None:
        self._out = out
        self.keys = keys
        self.size = None      # (columns, rows) the bar was last drawn for

    @property
    def out(self):
        return self._out or sys.stdout

    def _terminal(self) -> os.terminal_size | None:
        try:
            return os.get_terminal_size(self.out.fileno()) if self.out.isatty() else None
        except (OSError, ValueError, AttributeError):
            return None

    def paint(self) -> str:
        """The codes that draw the bar and put the cursor back. Drawn again with every log line, so a resized or
        cleared window gets it back."""
        size = self._terminal()
        if size is None:
            return ""
        if size.lines < MIN_ROWS:
            shown, self.size = self.size, None
            return "\0337\033[r\0338" if shown else ""
        last = size.lines - len(self.keys)                    # the last row that scrolls
        rows = "".join(f"\033[{last + n};1H\033[0;7m{' ' + text:<{size.columns}.{size.columns}}\033[0m"
                       for n, text in enumerate(self.keys, 1))
        moved, self.size = size != self.size, size
        room = "\n" * len(self.keys) if moved else ""         # push what is on the bottom rows up, out of the bar's way
        return f"{room}\0337\033[1;{last}r{rows}" + (f"\033[{last};1H" if moved else "\0338")

    def print(self, message: str) -> None:
        self.out.write(f"{message}\n{self.paint()}")
        self.out.flush()

    def close(self) -> None:
        """Give the whole window back to the shell."""
        if self.size is None:
            return
        last, self.size = self.size.lines - len(self.keys), None
        self.out.write(f"\0337\033[r\033[{last + 1};1H\033[J\0338")
        self.out.flush()
