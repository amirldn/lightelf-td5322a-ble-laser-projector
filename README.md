# Light Elf (LightElf) TD5322A BLE laser projector: Python control from a Mac

Drive a cheap **"Light Elf" Bluetooth (BLE) laser projector** from a Mac with Python: draw your own vector
frames and single-stroke text, play the projector's built-in effects, use its Program mode, and run
timed shows. One is a 6-minute New Year's Eve countdown that lands every cue on the second. Another
is an 11-hour all-night set with a live operator console.

Everything here was worked out on real hardware and checked with a webcam pointed at the wall. The
hardware lessons are in **[docs/FINDINGS.md](docs/FINDINGS.md)**, the drawing techniques are in
**[docs/DRAWING.md](docs/DRAWING.md)**, and there's a preview gallery at **[docs/index.html](docs/index.html)**.

> Built on **[aderusha/lightelf_laser](https://github.com/aderusha/lightelf_laser)** (MIT), a Home Assistant
> integration that reverse-engineered the protocol. `lightelf/protocol.py`, `lightelf/svg.py`,
> `lightelf/hershey.py` and the Hershey fonts are vendored from it, and its licence is kept in
> [`lightelf/LICENSE-lightelf_laser`](lightelf/LICENSE-lightelf_laser). The effect thumbnails in the gallery
> also come from that project. Thank you!

![Countdown contact sheet](docs/img/countdown-sheet.webp)

## Hardware tested

| | |
|---|---|
| Board | `TD5322A_V3.1.2BLE` |
| Status reply | `device_type 0`, firmware version 4 (old "cmd_new_type off" protocol) |
| App | Light Elf / 灯控精灵 2.0.4 |

Other Light Elf units may use the newer protocol (180-byte writes, different command types). `tools.probe` tells
you what yours reports. The sending tools check for `device_type 0` and stop otherwise.

## Quick start

```bash
python3 -m venv .venv
.venv/bin/pip install bleak pillow

# 1. find the projector (read-only: scan + status query, no light output)
.venv/bin/python -u -m tools.probe            # list nearby BLE devices
.venv/bin/python -u -m tools.probe --diff     # scan with the projector off, then on, to spot it
.venv/bin/python -u -m tools.probe --address <laser-address>

# 2. draw something (previews are written to previews/; nothing is sent without --send)
.venv/bin/python -u -m tools.draw
.venv/bin/python -u -m tools.draw --send --address <laser-address>

# 3. built-in effects (families: line, animation, christmas, outdoor; 1..50)
.venv/bin/python -u -m tools.effects --address <laser-address> --seconds 6 line:25 line:46

# 4. the NYE countdown: dry run, fake-laser simulation, rehearsal, the real thing
.venv/bin/python -u -m tools.countdown                                   # timeline + previews
.venv/bin/python -u -m tools.countdown --simulate --rehearse 20 --from -15 --until 5
.venv/bin/python -u -m tools.countdown --send --address <laser-address> --rehearse 200

# 5. the all-night set (18:00 -> 05:00): dry run, then watch it at 60x on a fake laser
.venv/bin/python -u -m tools.night
.venv/bin/python -u -m tools.night --simulate --speed 60

# tests (offline, no Bluetooth)
.venv/bin/python -m unittest discover -s tests -t .
```

On macOS the address is a CoreBluetooth UUID (for example `XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX`), not a MAC.

### macOS permissions gotcha

macOS grants Bluetooth and camera access **per app**. A Python process started by a background agent or an IDE
helper without that permission either hangs while scanning or never finds the device. Run the BLE tools (and
`tools.webcam`) **from a terminal app that has Bluetooth (and Camera) permission** in System Settings →
Privacy & Security. The first run there shows the permission prompt.

## Make it yours

`shows/settings.py` holds the personal bits, with generic defaults:

- `PARTY_NAME`, drawn in the title cards (default `"NYE PARTY"`).
- `LOGO_DIR` / `LOGO_MARK` / `LOGO_SIGNATURE` / `LOGO_WORDMARK`: your logo SVGs. They aren't included. If they're
  missing, the shows draw a placeholder trefoil knot.

Put your values in `shows/settings_local.py`, which is gitignored. Logos are traced as stroke outlines. See
[DRAWING.md](docs/DRAWING.md#svg-logos) for what works.

## Layout

| Path | What |
|---|---|
| `lightelf/protocol.py` | command builders/parsers (vendored from lightelf_laser) |
| `lightelf/client.py` | BLE client with safe pacing (20-byte writes, 30 ms apart, ≥ 0.3 s between commands) |
| `lightelf/art.py`, `svg.py`, `hershey.py` | vector frames, SVG flattening, single-stroke Hershey text |
| `lightelf/native.py` | built-in effects (4 families × 50) |
| `lightelf/program.py` | Program mode (mode 7): stored scenes with **no title cards** |
| `lightelf/show.py` | cue engine: one frame / effect per cue, landed on the beat |
| `lightelf/live.py` | all-night runner: hard cues, soft fill, operator keys, reconnects, clock resync |
| `lightelf/sheet.py` | contact sheets for previews |
| `shows/` | the NYE countdown, the night plan, brand looks, haze beam looks, curated picks |
| `tools/` | CLIs: probe, draw, logo, effects, countdown, night, sampler, Program tests/surveys, webcam, speed tests |
| `docs/` | findings, drawing guide, original design notes, gallery page |
| `.claude/skills/lightelf-laser/` | a Claude Code skill that teaches an agent to drive the projector safely |

## Safety

- **Never aim the beam at people, animals, windows, mirrors or aircraft.** Even a cheap projector can cause eye
  injury. Scanning reduces the risk but doesn't remove it. A frozen galvo turns the whole output into a single dot.
- With haze, the beams become visible sheets and cones. Keep them **above head height**: tilt the projector at the
  ceiling or a high wall, and never let sheets, fans or dot beams cross faces.
- Keep `!` (panic: power off) in mind when running `tools.night`. Know where the projector's power switch is.
- Check local rules before using a laser at a public event.

## Licence

MIT, see [LICENSE](LICENSE). Vendored code: MIT © LightElf Laser contributors
([`lightelf/LICENSE-lightelf_laser`](lightelf/LICENSE-lightelf_laser)). Hershey font data: see
[`lightelf/fonts/NOTICE.md`](lightelf/fonts/NOTICE.md). This project isn't affiliated with the projector's
maker. The vendor app and anything extracted from it aren't distributed here.
