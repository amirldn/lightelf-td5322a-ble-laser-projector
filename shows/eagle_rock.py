"""Timing for the 5:16 Eagle Rock performance of Places to Be, not the single.

The first kick at 59.46 precedes the sustained bass by one beat. The next
three returns (92.92, 137.05, 181.19) are 32 bars apart at 174 BPM. The
pedal feedback changes tempo, so the coda uses individual file timestamps.
"""

from pathlib import Path
from urllib.parse import quote_plus

TITLE = "Fred again.. & Anderson .Paak - places to be (Eagle Rock, 16th April 2024) feat Chika"
ARTIST = "Fred again . ."
DURATION = 316.23
DROP = 59.460
QUIET_LEAD = 15.0  # seconds of silence after the playlist fade, before the first sample
BPM = 174.0
BAR = 240 / BPM
RETURNS = (92.92, 137.05, 181.19, 261.81)
AUDIO = Path(__file__).resolve().parents[1] / "music" / "eagle-rock.mp3"
URI = f"spotify:local:{quote_plus(ARTIST)}::{quote_plus(TITLE)}:{int(DURATION)}"


def matches(state) -> bool:
    """Spotify's local ID is a URI. Never match a studio track or another 316-second file."""
    return state.track_id == URI and abs(state.duration - DURATION) < 1
