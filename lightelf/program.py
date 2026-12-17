"""Program mode (firmware mode 7): built-in graphics addressed directly, with no family title cards.

A scene is the app's 13 DMX-style channels plus a play time. Channel order (app pis.js cnfList, and the
manual's "Scene Edit" screen): 0 graphic, 1 group, 2 colour, 3 colour flow, 4 size, 5 zoom, 6 rotation,
7 h-flip, 8 v-flip, 9 h-move, 10 v-move, 11 wave, 12 gradual draw. Up to 20 scenes; the projector plays
them in order by itself. Selecting and playing scenes needs only the group sizes below. The pictures' point
data (lightelf/data/program_graphics.json) is decoded from the vendor app and is NOT distributed with this
repo; it is only used to draw preview tiles. docs/FINDINGS.md explains how to extract it yourself.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

from lightelf.protocol import mode_command, pis_list_command

DATA_FILE = Path(__file__).parent / "data" / "program_graphics.json"
# Pictures per group on this firmware (TD5322A_V3.1.2BLE, as listed by the app).
GROUP_COUNTS = {"lines": 52, "arcs": 52, "bright_dots": 26, "dots": 26, "christmas": 78, "animation_a": 51,
                "animation_b": 14}


@cache
def catalogue() -> dict:
    """{group: {"count": n, "graphics": [[x, y, colour, ...], ...]}} from the optional extracted data file."""
    if not DATA_FILE.is_file():
        raise FileNotFoundError(f"{DATA_FILE} is not installed (vendor data, not distributed); "
                                "see docs/FINDINGS.md 'Program-mode point data'. Scenes still work without it.")
    return json.loads(DATA_FILE.read_text())

# group name -> index used by the app's convertPicIdxTo255 (DMX group value = 25 x index)
GROUPS = {"lines": 0, "arcs": 1, "bright_dots": 2, "dots": 3, "christmas": 4, "animation_a": 5, "animation_b": 6}
CHANNELS = ("graphic", "group", "color", "flow", "size", "zoom", "rotate", "hflip", "vflip", "hmove", "vmove",
            "wave", "draw")
MAX_SCENES = 20


def addressable(group: str, picture: int) -> bool:
    if not 0 <= picture < GROUP_COUNTS[group]:
        return False
    if group == "christmas":   # the app's lookup table reaches only these pictures
        return picture <= 20 or picture in (22, 24, 30) or 70 <= picture <= 77
    return True


def dmx(group: str, picture: int) -> tuple[int, int]:
    """(graphic value, group value) exactly as the app's convertPicIdxTo255 (non-ILDA firmware)."""
    if not addressable(group, picture):
        raise ValueError(f"{group} #{picture} cannot be selected in Program mode")
    g = GROUPS[group]
    if g == 4:
        special = {20: 100, 22: 105, 24: 110, 30: 115}
        shape = 5 * picture if picture <= 19 else (5 * (picture - 70) + 120 if picture >= 70 else special[picture])
    elif g in (2, 3):
        shape = 10 * picture
    else:
        shape = 5 * picture
    return shape, 25 * g


@dataclass
class Scene:
    group: str
    picture: int
    seconds: float = 5.0
    channels: dict = field(default_factory=dict)   # e.g. {"color": 80, "rotate": 150}

    def values(self) -> list[int]:
        shape, group = dmx(self.group, self.picture)
        v = {"graphic": shape, "group": group, "color": 80, **self.channels}
        unknown = set(v) - set(CHANNELS)
        if unknown:
            raise ValueError(f"unknown channels {unknown}")
        out = [int(v.get(name, 0)) for name in CHANNELS]
        if any(not 0 <= x <= 255 for x in out):
            raise ValueError(f"channel out of range: {out}")
        if not 0.1 <= self.seconds <= 25.5:
            raise ValueError("scene time must be 0.1-25.5 s on this firmware")
        return out + [round(10 * self.seconds)]


def scenes_command(scenes: list[Scene]) -> str:
    if not 1 <= len(scenes) <= MAX_SCENES:
        raise ValueError(f"1-{MAX_SCENES} scenes")
    return pis_list_command([s.values() for s in scenes], cmd_new_type=False)


def enter_command() -> str:
    return mode_command(mode="program")
