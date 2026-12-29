"""Fit the shows to the room: how big the picture is, where it sits, and straightening a tilted projector.

Saved per room in calibration.json at the repo root (not in git: it's about your wall). Two layers:

* size (10-100): the projector's own display-size setting. It shrinks EVERYTHING in hardware (our drawings, the
  built-in Program graphics and effects) and stays sharp: the mirrors just swing less. Sent when a show connects
  (lightelf/live.py), keeping every other setting exactly as the projector had it.
* x, y, rotate, scale, keystone_v, keystone_h: applied to our own drawn frames just before they are sent
  (lightelf/show.py, tools.logo, tools.draw). The projector's built-in graphics can't be moved or straightened
  this way, so aim the projector square-on first and use these for the last bit.

crop_bottom / crop_top / crop_left / crop_right (projector units, -400..400, after all the above): nothing of
our drawings is drawn past them, so a picture can be large without coming down to eye level. Lines that cross
a crop edge are cut exactly at it. The projector's built-in graphics ignore the crop: keep those above heads by
aiming the projector high, and/or cap their size with builtin_size.

builtin_size (0-255): the smallest the projector's Program size channel may be (0 = full size, larger = smaller,
~60 = about 60 %). Every Program scene in a show is held at least this small, so the built-in graphics stay
inside a centred area you choose. (Built-in effect families have no size channel: only `size` shrinks those.)

Keystone is a true perspective correction: keystone_v > 0 narrows the top (a projector tilted up draws its top
wider), keystone_h > 0 narrows the right. Typical values are under 0.3. Tune it all with tools.calibrate.
"""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, fields
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "calibration.json"
LIMIT = 400          # the projector's coordinate space is -400..400


@dataclass(frozen=True)
class Calibration:
    size: int | None = None        # projector display size 10-100 (None: leave the projector's own setting)
    x: float = 0.0                 # shift right, in drawing units (the show area is +-340)
    y: float = 0.0                 # shift up
    rotate: float = 0.0            # degrees anticlockwise
    scale: float = 1.0             # extra software scale (prefer `size`: it also shrinks the built-in graphics)
    keystone_v: float = 0.0        # > 0 narrows the top
    keystone_h: float = 0.0        # > 0 narrows the right
    crop_bottom: float | None = None   # nothing drawn below this y (projector units, after the moves above)
    crop_top: float | None = None
    crop_left: float | None = None
    crop_right: float | None = None
    builtin_size: int | None = None    # Program scenes' size channel held at least this (larger = smaller)

    @property
    def identity(self) -> bool:
        return ((self.x, self.y, self.rotate, self.scale, self.keystone_v, self.keystone_h) == (0, 0, 0, 1, 0, 0)
                and not self.cropped)

    @property
    def cropped(self) -> bool:
        return any(v is not None for v in (self.crop_bottom, self.crop_top, self.crop_left, self.crop_right))

    def window(self) -> tuple[float, float, float, float]:
        """(left, bottom, right, top): where drawing is allowed."""
        pick = lambda v, default: default if v is None else max(-LIMIT, min(LIMIT, v))
        return (pick(self.crop_left, -LIMIT), pick(self.crop_bottom, -LIMIT),
                pick(self.crop_right, LIMIT), pick(self.crop_top, LIMIT))

    def point(self, x: float, y: float) -> tuple[float, float]:
        x, y = x * self.scale, y * self.scale
        if self.rotate:
            a = math.radians(self.rotate)
            x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        w = 1.0 + self.keystone_h * x / LIMIT + self.keystone_v * y / LIMIT
        if w > 0.05:
            x, y = x / w, y / w
        return x + self.x, y + self.y

    def apply(self, points):
        """Points [[x, y, colour, flags], ...] moved onto the wall, then cropped; anything pushed past the edge of
        the projector's space is held at it."""
        if self.identity:
            return points
        moved = []
        for p in points:
            x, y = self.point(p[0], p[1])
            moved.append([max(-LIMIT, min(LIMIT, x)), max(-LIMIT, min(LIMIT, y)), *p[2:]])
        if self.cropped:
            moved = same_count(crop(moved, self.window()), len(moved))
        return [[round(p[0]), round(p[1]), *p[2:]] for p in moved]

    def scene_channels(self, channels: dict) -> dict:
        """A Program scene's channels with its size held to builtin_size (never made bigger)."""
        if not self.builtin_size:
            return channels
        return {**channels, "size": min(255, max(int(channels.get("size", 0)), int(self.builtin_size)))}

    def save(self, path: Path = PATH) -> None:
        path.write_text(json.dumps({k: v for k, v in asdict(self).items()}, indent=1) + "\n")


def crop(points, window):
    """Cut a frame to window = (left, bottom, right, top). A frame is a path: each point is reached by a line in
    its own colour (colour 0 = a blanked move). A lit line that leaves the window is cut where it crosses the
    edge, and the path moves dark until it comes back in. A frame entirely outside comes back as one dark point
    at the centre of the window (the projector needs at least one)."""
    left, bottom, right, top = window
    inside = lambda x, y: left <= x <= right and bottom <= y <= top
    out = []

    def dark_to(x, y, entry=False):
        out.append([x, y, 0, 0, "entry"] if entry else [x, y, 0, 0])

    prev = None
    for p in points:
        x, y = p[0], p[1]
        if prev is None or not p[2]:                  # the first point, or a blanked move: just go there, dark
            if inside(x, y):
                dark_to(x, y)
            prev = (x, y)
            continue
        seg = _clip(prev[0], prev[1], x, y, window)
        if seg is not None:
            (ax, ay), (bx, by) = seg
            if not out or (out[-1][0], out[-1][1]) != (ax, ay):
                dark_to(ax, ay, entry=bool(out))      # came back in (or started outside): move dark to the entry
            out.append([bx, by, *p[2:]])
        prev = (x, y)
    if not out:
        out = [[(left + right) / 2, (bottom + top) / 2, 0, 0]]
    return out


def same_count(points, n):
    """`points` (from crop) made exactly n long, so a calibrated frame takes exactly as long to send as the one
    the show was timed with. Short: padded with dark points where the path ends. Long (each re-entry into the
    window costs one dark point): the shortest re-entering strokes are given up (moved over dark instead)."""
    points = [list(p) for p in points]
    while len(points) > n:
        entries = [i for i, p in enumerate(points[:-1]) if len(p) > 4]
        if not entries:
            points = points[:n]
            break
        i = min(entries, key=lambda k: math.dist(points[k][:2], points[k + 1][:2]))
        points[i + 1][2] = 0
        del points[i]
    points = [p[:4] if len(p) > 4 else p for p in points]
    while len(points) < n:
        points.append([points[-1][0], points[-1][1], 0, 0])
    return points


def _clip(x0, y0, x1, y1, window):
    """Liang-Barsky: the part of the segment inside the window, or None."""
    left, bottom, right, top = window
    dx, dy = x1 - x0, y1 - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - left), (dx, right - x0), (-dy, y0 - bottom), (dy, top - y0)):
        if p == 0:
            if q < 0:
                return None
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return None
    # An end that is inside comes back exactly as it was: a rounding error would look like a jump to crop()
    return ((x0, y0) if t0 == 0 else (x0 + t0 * dx, y0 + t0 * dy)), ((x1, y1) if t1 == 1 else (x0 + t1 * dx, y0 + t1 * dy))


def load(path: Path = PATH) -> Calibration:
    try:
        data = json.loads(path.read_text())
    except (OSError, ValueError):
        return Calibration()
    known = {f.name for f in fields(Calibration)}
    return Calibration(**{k: v for k, v in data.items() if k in known})


def settings_with(settings, **changes) -> str:
    """A settings write that changes only `changes` and keeps everything else as the projector reported it
    (settings are saved on the projector, so a write must never reset what it didn't mean to)."""
    from .protocol import settings_command

    values = dict(dmx_address=settings.dmx_address, channel=settings.channel, display_size=settings.display_size,
                  xy=settings.xy, red=settings.red, green=settings.green, blue=settings.blue, light=settings.light,
                  cfg=settings.cfg, power=settings.power)
    values.update(changes)
    return settings_command(**values, cmd_new_type=False)
