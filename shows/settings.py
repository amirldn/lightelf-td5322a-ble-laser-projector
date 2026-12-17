"""Per-party personalisation: the party's name and where its logo artwork lives.

The repo ships generic defaults. Put your own values in shows/settings_local.py
(gitignored, so your name and artwork never end up in a commit), for example:

    PARTY_NAME = "SAM'S NYE PARTY"
    LOGO_DIR = "/path/to/your/logo/svgs"
    LOGO_MARK = "my-symbol.svg"

Logo files that are missing are drawn as a placeholder knot (see shows.nye_countdown.logo),
so every show still builds, previews and runs without any artwork.
"""

from __future__ import annotations

from pathlib import Path

PARTY_NAME = "NYE PARTY"     # single-stroke capitals; long names get thinned to fit the 160-point budget
LOGO_DIR = Path(__file__).resolve().parent.parent / "logos"   # gitignored folder for your own SVGs
LOGO_MARK = "mark.svg"            # the main symbol (the show calls it the "A-Knot")
LOGO_SIGNATURE = "signature.svg"  # a second, more detailed version of the symbol
LOGO_WORDMARK = "wordmark.svg"    # a name / wordmark drawn under the symbol in lockups

try:
    from shows.settings_local import *  # noqa: F401,F403  (your overrides, not committed)
except ImportError:
    pass

LOGO_DIR = Path(LOGO_DIR)
