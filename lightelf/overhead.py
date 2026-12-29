"""Keep everything above the room's cut-off, when calibration.json has one (crop_bottom).

calibration.Calibration cuts our drawings at the line before they are sent, but two things happen after that, inside
the projector, where nothing can be cut:

* its built-in graphics (Program lists, effect families) always sit around the middle of its picture;
* its own motions turn, flip and scroll a drawing about that same middle, so one drawn high swings down below it.

Guard rewrites those commands on their way out (live.BleLink, tools.countdown). A built-in graphic becomes a drawing of
lines, in its colours, that is no longer to send if the list was long enough to hold one (a very short list takes
under 0.1 s more). A motion that would dip becomes one that turns about the upright axis, which keeps every height.

enrich() does better for a whole song show, whose timing is known: each built-in look becomes a run of beams that
change on the beat. shows/livefill.py does the same for live looks. Guard then only has the motions left to mind.
"""

from __future__ import annotations

import math
import zlib

from . import calibration, show
from .calibration import Calibration
from .program import CHANNELS, enter_command
from .protocol import block_payload, draw_points_command

_DRAW, _LIST, _MODE = "F0F1F2F3", "D0D1D2D3", enter_command()[:8]
SIZE, PULSE, TURN, FLIP, COIN, ROLL, WARP = 4, 5, 6, 7, 8, 10, 11      # places in a drawing's motion block
_HEAD_BYTES, _POINT_BYTES = 26, 5
FEWEST, MOST = 12, 80                                                  # points in a stand-in drawing
R = 320
# Program colour values -> drawing colours (1 red, 2 green, 3 blue, 4 yellow, 5 cyan, 6 purple, 7 white)
_COLOURS = {0: (7,), 16: (1,), 32: (6,), 48: (3,), 64: (2,), 80: (5, 3), 96: (2,), 112: (4,), 144: (5,), 176: (6,)}
_MANY = (1, 4, 2, 5, 3, 6)


def safe_motion(cnf: list[int], floor: float) -> list[int]:
    """A drawing's 13 motion values with nothing left that could carry it below `floor`."""
    out = list(cnf)
    dips = [out[i] for i in (TURN, FLIP) if out[i] >= 128]
    rolls = out[ROLL] > 0
    out[TURN] = out[FLIP] = out[ROLL] = 0
    if dips and not out[COIN]:
        out[COIN] = max(140, min(200, dips[0]))
    elif rolls and not any(out):
        out[WARP] = 110
    if floor > 0:                         # these shrink towards the middle, which is then below the line
        out[SIZE] = out[PULSE] = 0
    return out


# --- beams drawn by us -------------------------------------------------------------------------------------------
# family(step, n) -> strokes ([(x, y), ...], colour number) of at most n points in all. Successive steps of one family
# are the same idea moved on (opened, shifted, turned), so a run of them on the beat reads as one moving look.

def _along(i, of, r=R):
    return -r + 2 * r * i / max(1, of - 1)


def _ring(r, a):
    return r * math.cos(a), r * math.sin(a)


def _fan(step, n):
    """Beams from one point low in the middle, opening and closing."""
    k, wide = min(13, n // 2), (.35, .7, 1.0, .7)[step % 4]
    return [([(0, -R), (_along(i, k) * wide, R - 90 * abs(_along(i, k)) / R * wide)], i) for i in range(k)]


def _scissor(step, n):
    """Two fans from the two lower corners, crossing further along each time."""
    k, lean = min(7, n // 4), (0, 90, 180, 90)[step % 4]
    left = [([(-R, -R), (-R + (2 * R - lean) * (i + 1) / k, R - lean * i / k)], 0) for i in range(k)]
    return left + [([(-x, y) for x, y in stroke], 1) for stroke, _ in left]


def _lattice(step, n):
    """Slanting beams both ways: a net that shifts sideways."""
    k, lean = min(8, n // 4), (120, 200, 280, 200)[step % 4]
    place = [_along(i, k, R - lean / 2) for i in range(k)]
    return [([(x - lean / 2, -R), (x + lean / 2, R)], 0) for x in place] + [([(x + lean / 2, -R), (x - lean / 2, R)], 1) for x in place]


def _star(step, n):
    """A star in one line, whose points sharpen."""
    m, skip = min(11, FEWEST - 1), (3, 4, 5, 4)[step % 4]            # 11 is prime: always one line through every corner
    corner = lambda r, i, by: _ring(r, math.pi / 2 + 2 * math.pi * by * i / m)
    out = [([corner(R, i, skip) for i in range(m + 1)], None)]
    if n >= 2 * (m + 1):
        out.append(([corner(R * .38, i, 1) for i in range(m + 1)], 1))
    return out


def _rays(step, n):
    """A burst with long and short rays that trade places and turn."""
    k = min(16, n // 2) // 2 * 2
    turn = step * math.pi / k
    return [([_ring(60 if (i + step) % 2 else 130, 2 * math.pi * i / k + turn), _ring(R if (i + step) % 2 else 225, 2 * math.pi * i / k + turn)], i)
            for i in range(k)]


def _tunnel(step, n):
    """Squares inside each other, each turned a little more: rushing towards you."""
    k = max(2, min(6, n // 5))
    return [([_ring(R * ((i + 1 + .5 * (step % 2)) / (k + .5)), math.pi / 4 + i * .22 + step * .2 + q * math.pi / 2)
              for q in range(5)], i) for i in range(k)]


def _spiral(step, n):
    m, turns = min(n, 56), 3 if n >= 40 else 2 if n >= 24 else 1.2
    way = -1 if step % 2 else 1
    return [([_ring(30 + (R - 30) * i / (m - 1), way * (2 * math.pi * turns * i / (m - 1)) + step * .8) for i in range(m)], None)]


def _knot(step, n):
    """Curves that cross themselves (Lissajous figures)."""
    if n < 30:
        return _star(step, n)
    m, (a, b) = min(n, 60), ((1, 2), (3, 2), (3, 4), (2, 3))[step % 4]
    if m < 44 and a + b > 5:
        a, b = 1, 2
    return [([(R * math.sin(2 * math.pi * a * i / (m - 1) + .3), 290 * math.sin(2 * math.pi * b * i / (m - 1))) for i in range(m)], None)]


def _curtain(step, n):
    """Hanging beams of different lengths, a wave running along them."""
    k = min(15, n // 2)
    return [([(_along(i, k), R), (_along(i, k), -60 - 260 * math.sin(i * 1.05 + step * math.pi / 2))], i // 2) for i in range(k)]


def _web(step, n):
    """Straight beams whose edges make a curve, in opposite corners."""
    k = min(9, n // 4)
    sx = 1 if step % 2 else -1
    one = [([(sx * R, R - 2 * R * i / k), (sx * (R - 2 * R * (i + 1) / k), -R)], 0) for i in range(k)]
    return one + [([(-x, -y) for x, y in stroke], 1) for stroke, _ in one]


def _helix(step, n):
    """Two waves twisted round each other, with rungs."""
    rungs = 0 if n < 28 else 5 if n < 44 else 7
    m, turns = min(24, (n - 2 * rungs) // 2), 1 if n < 28 else 1.5
    wave = lambda x, side: side * 230 * math.sin(math.pi * turns * (x + R) / R + step * math.pi / 2)
    out = [([(_along(i, m), wave(_along(i, m), side)) for i in range(m)], c) for c, side in ((0, 1), (1, -1))]
    return out + [([(x, wave(x, 1)), (x, wave(x, -1))], 2) for x in (_along(i, rungs + 2) for i in range(1, rungs + 1))]


def _cross(step, n):
    """Beams through one point that swings from side to side."""
    k, x0 = min(12, n // 2), (-150, 0, 150, 0)[step % 4]
    return [([(_along(i, k), -R), (max(-R, min(R, 2 * x0 - _along(i, k))), R)], i) for i in range(k)]


_COINS, _WAVES = ({COIN: 145}, {COIN: 165}, {COIN: 150, WARP: 40}), ({WARP: 90}, {WARP: 120}, {WARP: 60})
FAMILIES = {"fan": (_fan, _COINS), "scissor": (_scissor, _WAVES), "lattice": (_lattice, _COINS), "star": (_star, _COINS),
            "rays": (_rays, _COINS), "tunnel": (_tunnel, _COINS), "spiral": (_spiral, _COINS), "knot": (_knot, _COINS),
            "curtain": (_curtain, _WAVES), "web": (_web, _WAVES), "helix": (_helix, _COINS), "cross": (_cross, _WAVES)}
# words in a look's label -> the family most like it
_LIKE = (("fan", "fan"), ("sweep", "fan"), ("scissor", "scissor"), ("twin", "scissor"), ("weave", "lattice"),
         ("lattice", "lattice"), ("ladder", "helix"), ("rails", "curtain"), ("curtain", "curtain"), ("pinwheel", "rays"),
         ("burst", "rays"), ("star", "star"), ("iris", "tunnel"), ("tunnel", "tunnel"), ("gate", "tunnel"), ("rush", "tunnel"),
         ("rings", "spiral"), ("orbit", "knot"), ("spiral", "spiral"), ("bloom", "knot"), ("cross", "cross"), ("liquid", "helix"),
         ("sheet", "curtain"), ("wave", "helix"), ("riser", "rays"))


def family_for(label: str, avoid: str = "") -> str:
    """The family that suits a look's label. `avoid`: the one just used, so two looks running are never the same."""
    text = label.lower()
    fits = [family for word, family in _LIKE if word in text and family != avoid]
    rest = [f for f in FAMILIES if f != avoid]
    return fits[0] if fits else rest[zlib.crc32(text.encode()) % len(rest)]


def beams(family: str, step: int, n: int, colours) -> tuple[list[list[int]], dict]:
    """(a drawing of at most n points, its motion). The colours move along by one with every step."""
    draw, motions = FAMILIES[family]
    points = []
    for stroke, number in draw(step, n):
        points.append([*stroke[0], 0, 0])
        for k, (x, y) in enumerate(stroke[1:]):
            points.append([x, y, colours[((k * len(colours) // (len(stroke) - 1)) if number is None else number) % len(colours) - step % len(colours)], 0])
    return [[round(max(-R, min(R, x))), round(max(-R, min(R, y))), c, f] for x, y, c, f in points], motions[step // 4 % len(motions)]


# --- a song's built-in looks, as beams that change on the beat ------------------------------------------------------

EXTRA_SLACK = show.MIN_SLACK_SECONDS + .03
SEEN = .28                       # an extra drawing is only worth sending if it is up this long before the next one is sent


def _room_for(seconds: float) -> int:
    """How many points can be sent in this many seconds."""
    writes = int(seconds / (show.DEFAULT_WRITE_DELAY + show.WRITE_OVERHEAD_SECONDS))
    return (writes * show.WRITE_CHUNK_SIZE - _HEAD_BYTES) // _POINT_BYTES


def _colours_of(cue) -> tuple:
    return _scene_colours(block_payload(cue.commands[0], _LIST, "D4D5D6D7"))


def redraw(cue, family: str, step: int, n: int):
    """`cue` (a Program look) as one drawing of beams, same moment, id, hold and energy."""
    if n < FEWEST:                       # hardly any time to send it: a few plain beams
        family, n = "fan", max(6, n)
    points, motion = beams(family, step, min(MOST, n), _colours_of(cue))
    return show.encode(show.frame(cue.at, f"{cue.label} [{family}]", points, motion, hard=cue.hard, hold=cue.hold, id=cue.id,
                                  energy=cue.energy, drawn_beams=True))


def enrich(cues: list, bpm: float, room: Calibration | None = None) -> list:
    """A built song show for a room with a cut-off: every built-in look becomes beams that change on the beat until the
    next cue needs the wire. Every other cue keeps its time, and so does the first drawing of each look."""
    room = calibration.load() if room is None else room
    if room.crop_bottom is None:
        return cues
    beat, out, family, step = 60 / bpm, [], "", 0
    for cue, after in zip(cues, [*cues[1:], None]):
        if not show.is_program(cue):
            out.append(cue)
            continue
        free = cue.at - out[-1].at - show.COMMAND_GAP_SECONDS - EXTRA_SLACK if out else 1.0
        family = family_for(cue.label, avoid=family)
        out.append(redraw(cue, family, step, _room_for(min(.5, free))))
        end = after.send_start - show.COMMAND_GAP_SECONDS - EXTRA_SLACK if after else cue.at
        every = next((b * beat for b in (1, 2, 4) if b * beat >= show.COMMAND_GAP_SECONDS + SEEN + .2), 4 * beat)
        n = min(56, _room_for(every - show.COMMAND_GAP_SECONDS - SEEN))
        at = cue.at + every
        while at <= end:
            step += 1
            extra = redraw(cue, family, step, n)
            extra.at, extra.send_start = at, at - extra.seconds
            out.append(extra)
            at += every
        step += 1
    return out


def _scene_colours(payload: str) -> tuple:
    """The drawing colours of a Program list, from its hex payload: the first two it uses."""
    data = bytes.fromhex(payload)
    size, found = len(CHANNELS), []
    count = data[0] & 0x7F
    step = (len(data) - 2) // max(1, count)
    for i in range(count):
        scene = data[2 + i * step:2 + i * step + size]
        if 50 <= scene[1] < 100:                                       # the dot groups: a strobe's dark half
            continue
        for colour in _COLOURS.get(scene[2], _MANY if scene[2] >= 192 else (7,)):
            if colour not in found:
                found.append(colour)
    return tuple(found[:6 if len(found) > 5 else 2]) or (7,)


class Guard:
    """commands(hex) -> what to send instead: the same command, a safe one, or none."""

    def __init__(self, room: Calibration) -> None:
        self.room, self.turn, self.colours = room, 0, (5, 3)

    @property
    def on(self) -> bool:
        return self.room.crop_bottom is not None

    def _drawing(self, n: int) -> str:
        self.turn += 1
        points, motion = beams([*FAMILIES][self.turn * 5 % len(FAMILIES)], self.turn, max(FEWEST, min(MOST, n)), self.colours)
        cnf = [motion.get(i, 0) for i in range(13)]
        return draw_points_command(self.room.apply(points), cnf_values=safe_motion(cnf, self.room.crop_bottom), cmd_new_type=False)

    def commands(self, command: str) -> list[str]:
        if not self.on:
            return [command]
        head = command[:8].upper()
        if head == _DRAW:
            cnf = list(bytes.fromhex(command[8:34]))
            return [command[:8] + bytes(safe_motion(cnf, self.room.crop_bottom)).hex().upper() + command[34:]]
        if head == _LIST:
            self.colours = _scene_colours(block_payload(command, _LIST, "D4D5D6D7"))
            return [self._drawing((len(command) // 2 - _HEAD_BYTES) // _POINT_BYTES)]
        if head == _MODE:                                              # Program mode has nothing to play; an effect
            return [] if command == enter_command() else [self._drawing(FEWEST * 2)]     # family gets a stand-in
        return [command]


class Guarded:
    """A connected laser that everything is sent to through a Guard (for show.play)."""

    def __init__(self, laser, room: Calibration | None = None) -> None:
        self.laser, self.guard = laser, Guard(calibration.load() if room is None else room)

    async def send(self, command: str) -> None:
        for safe in self.guard.commands(command):
            await self.laser.send(safe)
