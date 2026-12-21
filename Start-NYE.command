#!/bin/zsh
# THE REAL NIGHT. Double-click on the 31st, before 21:30. Run in macOS Terminal and leave the window open.
# To practise, use Rehearse-NYE.command instead.
set -eu
cd "${0:A:h}"
echo 'Checking this Mac…'
if ! .venv/bin/python -m tools.preflight; then
    echo
    echo 'Fix the lines marked !! and open this again, or press Return to start anyway (Ctrl-C to stop).'
    read -r
fi
echo 'LIVE LASER • the real night • To switch the laser off immediately, type ! then Return here.'
exec .venv/bin/python -u -m tools.night --send --spotify --audio-latency 0.06 --govee off
