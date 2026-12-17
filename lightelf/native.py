"""Firmware-native animations: the projector's built-in effect library.

Each effect is selected with one C0 mode command (~110 bytes, ~0.2 s at the
client's safe rate); the projector then animates it at full speed itself.
Family table and command sequence mirror lightelf_laser's
bluetooth_client._native_builtin_commands, which mapped 4 families x 50 effects.
"""

from __future__ import annotations

from .protocol import (
    PROJECT_SELECTED,
    ProjectSelection,
    mode_command,
    point_play_command,
)

# family -> (mode id, project id). Each family has effects 1..50.
FAMILIES = {
    "line": (2, 2),
    "animation": (3, 3),
    "christmas": (5, 5),
    "outdoor": (6, 6),
}
EFFECTS_PER_FAMILY = 50
COLORS = {"original": 9, "red": 1, "green": 2, "blue": 3, "yellow": 4,
          "cyan": 5, "purple": 6, "white": 7, "jump": 8}


def effect_commands(
    family: str,
    index: int,
    *,
    color: str = "original",
    size: int = 50,
    speed: int = 70,
    sound_reactive: bool = False,
    sensitivity: int = 50,
    clear_playback: bool = True,
) -> list[str]:
    """Commands that start built-in effect `index` (1-based) of `family`.

    clear_playback sends the stop-stored-picture command first, as lightelf_laser does.
    The official app does NOT send it before a mode command (only on its playlist page);
    tools/title_test.py checks whether it causes the family title-card flashes.
    """
    if family not in FAMILIES:
        raise ValueError(f"unknown family {family!r}; known: {', '.join(FAMILIES)}")
    if not 1 <= index <= EFFECTS_PER_FAMILY:
        raise ValueError(f"effect index must be 1..{EFFECTS_PER_FAMILY}")
    mode, project = FAMILIES[family]
    commands = [point_play_command("")] if clear_playback else []
    return commands + [
        mode_command(
            mode=mode,
            color=COLORS[color],
            size_percent=size,
            speed_percent=speed,
            distance_percent=50,
            playback="sound" if sound_reactive else "auto",
            sound_percent=sensitivity,
            projects={project: ProjectSelection(
                py_mode=PROJECT_SELECTED, selected_patterns=(index,), preview_pattern=index)},
        ),
    ]
