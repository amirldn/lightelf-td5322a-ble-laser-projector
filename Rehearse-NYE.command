#!/bin/zsh
# Run locally in macOS Terminal with the operator present and the beam path clear.
set -eu
cd "${0:A:h}"
mkdir -p logs
touch logs/nye-rehearsal.lock
zmodload zsh/system
if ! zsystem flock -t 0 -f lockfd logs/nye-rehearsal.lock; then
    echo 'Another rehearsal is already running. Check the original Terminal window.'
    exit 1
fi
echo 'Checking Bluetooth access and Spotify before the two-minute clock starts…'
.venv/bin/python - <<'PY'
import CoreBluetooth as bt
from lightelf.spotify import SpotifyApp
from lightelf.nye_audio import firefly_context, load_local

if bt.CBManager.authorization() in (bt.CBManagerAuthorizationDenied, bt.CBManagerAuthorizationRestricted):
    raise SystemExit("Bluetooth unavailable. Check System Settings → Privacy & Security → Bluetooth → Terminal.")
spotify = SpotifyApp()
spotify.allowed = True  # Bound the optional check even if Spotify is unresponsive.
state = spotify.read()
if state.status.startswith("error") or state.status == "not running":
    print(f"WARNING: Spotify {state.status}. The MP3 will still play. Pause Spotify manually if needed.")
else:
    print(f"Spotify {state.status} {state.title}")
print(f"Eagle Rock ready ({load_local().duration():.2f} s)")
try:
    firefly_context()
    print("Firefly ready in the NYE playlist, 10 seconds after Eagle Rock ends.")
except (OSError, ValueError) as error:
    print(f"Playlist unavailable ({error}). Firefly will need a manual start.")
PY
echo 'LIVE LASER • 23:58 rehearsal • To switch the laser off immediately, type ! then Return here.'
.venv/bin/python -u -m tools.night --send --spotify --audio-latency 0.06 \
    --nye-audio local --at 23:58 --govee off --countdown-only
