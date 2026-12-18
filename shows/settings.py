"""Per-party personalisation: the party's name and where its logo artwork lives.

The repo ships generic defaults. Put your own values in shows/settings_local.py
(gitignored, so your name and artwork never end up in a commit), for example:

    PARTY_NAME = "SAM'S NYE PARTY"
    LOGO_DIR = "/path/to/your/logo/svgs"
    LOGO_MARK = "my-symbol.svg"

Logo files that are missing are drawn as a placeholder knot (see shows.nye_countdown.logo),
so every show still builds, previews and runs without any artwork.

Wayfinding signage (shows/signage.py) is personalised here too: where things are, and every word it says, e.g.

    DRAW_BOARD_SIDE = "left"
    DRAW_BOARD_LOCATION = "BY THE WINDOW"
    CHIP_SIDE = "right"
    CHIP_LOCATION = "BY THE FRONT DOOR"
    CHIP_ROUTE = [("right", "HALLWAY"), ("ahead", "TO THE END"), ("left", "FRONT DOOR")]
    SIGNAGE_TEXT = {"draw_go": ("HAVE A", "GO")}      # only the lines you want to change
"""

from __future__ import annotations

from pathlib import Path

PARTY_NAME = "NYE PARTY"     # single-stroke capitals; long names get thinned to fit the 160-point budget
LOGO_DIR = Path(__file__).resolve().parent.parent / "logos"   # gitignored folder for your own SVGs
LOGO_MARK = "mark.svg"            # the main symbol (the show calls it the "A-Knot")
LOGO_SIGNATURE = "signature.svg"  # a second, more detailed version of the symbol
LOGO_WORDMARK = "wordmark.svg"    # a name / wordmark drawn under the symbol in lockups

# --- signage: wayfinding that plays every now and then (shows/signage.py) ------------------------------
# Sides are as a guest sees them, facing the wall the laser draws on. Single-stroke capitals throughout.
SIGNAGE = True                    # False: the night plays no signage at all
MIRROR_X = False                  # True if the projector's picture is mirrored left-right on your wall
DRAW_BOARD_SIDE = "right"         # the "draw yourself" board: "left" | "right" | "none" (none = no arrows)
DRAW_BOARD_LOCATION = ""          # optional, said after the arrows: "IN THE CORNER", "BY THE WINDOW"
CHIP_SIDE = "none"                # where guests collect their take-home chip: "left" | "right" | "behind" | "none"
CHIP_LOCATION = ""                # optional: "BY THE FRONT DOOR"
CHIP_ROUTE: list = []             # optional turn-by-turn beats: [("right" | "left" | "ahead", "CAPTION"), ...]
CHIP_CODE = "A01"                 # the sample identifier drawn on the back of the chip
CHIP_BAND = "NYE '26"             # the lettering round the bottom of the chip (the party name goes round the top)
SIGNAGE_TEXT = {                  # every line the signage says. {board} / {chips} = the locations above,
    "draw_ask": ("HAVE YOU", "DRAWN", "YOURSELF", "YET?"),         # {hours} = "3 HOURS" (to midnight)
    "draw_go": ("TRY IT", "OUT"),
    "draw_title": ("DRAW", "YOURSELF"),
    "draw_turn": ("YOUR", "TURN"),
    "draw_you": "YOU?",
    "draw_hours": ("{hours} LEFT", "TO DRAW", "{old} YOU"),
    "draw_new": ("NEW YEAR", "NEW FACE"),
    "draw_where": ("THE BOARD'S", "{board}"),
    "chip_ask": ("GOT YOUR", "CHIP?"),
    "chip_name": ("YOUR NAME", "IS ON IT"),
    "chip_take": ("TAKE YOURS", "HOME"),
    "chip_where": ("GRAB YOURS", "{chips}"),
    "chip_forgot": ("FORGETTING", "SOMETHING?"),
    "chip_leaving": ("LEAVING?", "YOUR CHIP", "IS WAITING"),
    "chip_last": ("DON'T LEAVE", "WITHOUT", "YOUR CHIP"),
}
_SIGNAGE_TEXT = dict(SIGNAGE_TEXT)

try:
    from shows.settings_local import *  # noqa: F401,F403  (your overrides, not committed)
except ImportError:
    pass

LOGO_DIR = Path(LOGO_DIR)
SIGNAGE_TEXT = {**_SIGNAGE_TEXT, **SIGNAGE_TEXT}   # a local SIGNAGE_TEXT only needs the lines it changes
