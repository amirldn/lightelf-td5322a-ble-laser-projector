"""A tiny NightPlan for engine tests and for tools.night until shows/night.py exists.

Implements the interface in docs/night-design.md with made-up phases and a few
effects. Deterministic for a given seed. Not the real curation.
"""

from __future__ import annotations

import random
from dataclasses import dataclass
from datetime import datetime

from lightelf import art, show
from lightelf.show import Cue, blackout, builtin, frame

EVENT_MIDNIGHT = datetime(2027, 1, 1, 0, 0)
H = 3600.0


@dataclass
class Phase:
    name: str
    start: float
    end: float
    energy: tuple[int, int]
    hold: tuple[float, float]


PHASES = [
    Phase("sundowner", -6 * H, -4.5 * H, (1, 2), (60, 90)),
    Phase("into_wild", -4.5 * H, -2.5 * H, (2, 3), (40, 60)),
    Phase("build", -2.5 * H, -1 * H, (2, 4), (25, 40)),
    Phase("peak", -1 * H, -600, (3, 5), (20, 30)),
    Phase("gather", -600, 0, (1, 2), (30, 45)),
    Phase("new_year", 0, 1.5 * H, (3, 5), (15, 25)),
    Phase("sunrise", 1.5 * H, 5 * H, (1, 2), (60, 90)),
]

# (family, index, energy)
POOL = [("animation", 3, 2), ("animation", 20, 2), ("animation", 41, 1), ("line", 25, 3),
        ("line", 2, 3), ("animation", 45, 4), ("animation", 2, 5), ("line", 42, 4), ("christmas", 31, 1)]


def words(text: str, color: str = "white", height: float = 120) -> list[list[int]]:
    return art.to_points(art.text(text, height=height), art.COLORS[color], steps=2)


def countdown_cues() -> list[Cue]:
    from shows import nye_countdown
    return nye_countdown.cues()


class StubPlan:
    def __init__(self, seed: int = 1, *, hard=None, locks=None, with_countdown: bool = True,
                 soft_error: Exception | None = None, big_frames: bool = False) -> None:
        self.rng = random.Random(seed)
        self._hard_factory = hard
        self._locks = locks
        self.with_countdown = with_countdown
        self.soft_error = soft_error
        self.big_frames = big_frames
        self.queue: list[Cue] = []
        self.injected: list[tuple[str, float]] = []

    # -- interface ------------------------------------------------------------

    def hard_cues(self) -> list[Cue]:
        if self._hard_factory is not None:
            return self._hard_factory()
        cues = [
            frame(-6 * H, "WELCOME", words("WELCOME", "yellow"), hold=60, id="frame:welcome"),
            frame(-3 * H, "3 HOURS TO GO", words("3 HOURS", "cyan"), "coin", hold=30, id="frame:hours"),
            # the real countdown owns T-10:00 onwards (its "10:00" marker), so the stub marks 30 minutes instead
            frame(-1800, "30 MIN", words("30 MIN", "cyan"), hold=30, id="frame:minutes"),
            frame(1 * H, "2027", words("2027", "yellow", 200), "coin", hold=30, id="frame:2027"),
            blackout(5 * H, "Good night: dark", id="blackout:end"),
        ]
        if self.with_countdown:
            cues += countdown_cues()
        return cues

    def lock_windows(self) -> list[tuple[float, float]]:
        if self._locks is not None:
            return self._locks
        if not self.with_countdown:
            return []
        built = show.build(countdown_cues())
        return [(built[0].send_start - 15, built[-1].at + 120)]

    def phase_at(self, t: float) -> Phase | None:
        return next((p for p in PHASES if p.start <= t < p.end), None)

    def next_soft(self, t: float, ctx) -> Cue | None:
        if self.soft_error is not None:
            raise self.soft_error
        phase = self.phase_at(t)
        if phase is None:
            return None
        if self.queue:
            return self.queue.pop(0)
        hold = self.rng.uniform(*phase.hold)
        if self.big_frames:
            return frame(t, "big spark", art.to_points(art.spark(radius=230), 1, steps=4, budget=160),
                         hold=hold, id="frame:spark")
        lo, hi = phase.energy
        hi = min(5, hi + ctx.energy_bias)
        choices = [p for p in POOL if lo <= p[2] <= hi and f"{p[0]}:{p[1]}" not in ctx.recent[-3:]] or POOL
        family, index, energy = self.rng.choice(choices)
        return builtin(t, f"{phase.name}: {family} {index}", family, index, hold=hold, energy=energy)

    def inject(self, piece: str, t: float) -> None:
        self.injected.append((piece, t))
        self.queue += [builtin(t, "go big: tunnel", "animation", 45, hold=15, energy=5),
                       builtin(t, "go big: lightning", "animation", 2, hold=10, energy=5)]

    def message_cue(self, text: str) -> Cue:
        return frame(0, f"message: {text}", words(text.upper(), "white", 110), hold=15, id="frame:message")
