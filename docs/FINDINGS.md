# Findings: the Light Elf projector over BLE

All of this was found on one unit, a `TD5322A_V3.1.2BLE` board (status reply `device_type 0`, firmware v4, old
protocol), driven from macOS with [bleak](https://github.com/hbldh/bleak). Most results were checked by pointing a
webcam at the wall. Dates are 2026-12. The raw working notes are in
[countdown-design.md](countdown-design.md) and [night-design.md](night-design.md).

The protocol itself (command blocks, checksums, the E0 query/challenge, draw and mode commands) was
reverse-engineered by [aderusha/lightelf_laser](https://github.com/aderusha/lightelf_laser). This page covers
what we learned on top of that.

---

## 1. BLE pacing: send little, send slowly, never stream

| Rule | Value | Why |
|---|---|---|
| Write size | **20 bytes**, unacknowledged | The official app (2.0.4, `utils/bluCtrl.js`) uses 20-byte writes for every non-`cmdNewType` projector. Our one 182-byte test corrupted frames (stray white lines, galvo noise). |
| Gap between writes | **30 ms default, never < 5 ms** | macOS gives unacknowledged writes no flow control: it accepts them instantly and silently drops or queues the excess. The app uses 10 ms (Android) / 2 ms (iOS). 30 ms is the proven-clean value here. |
| Gap between commands | **≥ 0.3 s of silence** | Back-to-back frames desynced the projector's parser. Every later frame, labels included, then drew as colour flashes with galvo noise. |
| After connect | wait 0.5 s, then query + challenge | The first query right after connect is often unanswered. Nothing is accepted until the E0 challenge passes. |

**Why streaming fails: the projector draws a frame while it is still arriving.** A 160-point frame is about 800
bytes, or about 1.3 s on the wire at the safe rate. The projector starts drawing the partial buffer at once, so
streamed "animation" shows torn shapes and runs at about 1.5 fps at best (`tools/speed_test.py`):

| Method | Result |
|---|---|
| 20 B unacked @ 30 ms | ~1.5 fps |
| 20 B acked | ~0.8 fps, occasional flashes |
| 182 B acked (~2 KB/s) | 5 fps, **corrupted frames + galvo noise**: it overran the projector's internal serial link |
| firmware motion (one frame + cnf block) | smooth |

So the design rule for everything in this repo: **one command per look**. Send a frame (or an effect, or a Program
scene list) once, and let the projector animate it with its own motion engine. A show is a sparse list of cues,
each scheduled to *finish* sending on its beat (`lightelf/show.py`).

## 2. Title cards on family change

The built-in effects come in families: line, animation, christmas, outdoor, 50 each. Effect #1 of each family is a
**title card**: "线条 Line", "动画 Animation", "Merry Christmas" (with a tree).

- The projector plays the card **whenever it changes family**, even when you ask for effect #25.
- Switching inside one family never shows it. Our own drawn frames never show it.
- The stop-picture command that lightelf_laser sends before effects is **not** the cause (A/B tested, `tools/title_test.py`).

What **failed** to mask it:

1. laser off for 2–4 s around the switch (the card plays as soon as light is back);
2. sending the effect twice while dark;
3. covering it with a blank drawn frame, then re-selecting the effect.

What works: **stay in one family** (we use LINE), or use Program mode (below).

### Family memory and priming

The projector remembers which built-in family it last played. Program mode and drawn frames **don't
change** that memory. Line effect 25 → Program → Line effect 25 showed no card. So with Line effects + Program
scenes + your own frames, you get **zero title cards**, as long as one Line effect is played ("primed") before the
audience arrives. If the projector was left in another family, its card plays once, at the prime.

## 3. Program mode (mode 7): built-in graphics with no title cards

Program mode plays up to **20 stored scenes** in order, timed by the projector itself. It never showed a title
card, on entry or between scenes from different groups.

**Scene** = 13 DMX-style channels + play time × 10 (0.1–25.5 s):

| # | Channel | Notes (webcam-verified) |
|---|---|---|
| 0 | graphic | `5 × picture` (`10 × picture` for the two dot groups) |
| 1 | group | 25 apart: lines 0, arcs 25, bright dots 50, dots 75, christmas 100, animation A 125, animation B 150 |
| 2 | colour | 0 white, 16 red, 32 violet, 48 blue, 64 green, **80 the graphic's own colours** (app default), 96 green, 112–192 two/three-colour segments, 208–240 dashed segments |
| 3 | colour flow | 150 colours cycle (140 slow … 250 fast) |
| 4 | size | 0 = full size; larger = smaller (60 ≈ 60 %, 200 tiny). Above ~90 asymmetric shapes bend, so use the big range on round/symmetric graphics |
| 5 | zoom | 150 pulsing/squash animation |
| 6 | rotate | **0–64 = a fixed angle across a half turn** (0 upside down, 32 a quarter turn, 64 upright); 128+ continuous spin (140 slow, 250 fast) |
| 7 | h-flip | 150 tumble around the horizontal axis; 32 = frozen edge-on (a flat line) |
| 8 | v-flip | 150 coin flip; 32 = frozen edge-on (a vertical line) |
| 9 / 10 | h-move / v-move | 150 drifting |
| 11 | wave | 150 wobbly lines; 250 nearly unreadable |
| 12 | gradual draw | 150 draw-on loop |

Group sizes on this firmware: lines 52, arcs 52, bright dots 26, dots 26, christmas 78 (the app's lookup reaches
only some of them), animation A 51, animation B 14. The encoding mirrors the app's `convertPicIdxTo255`. See
`lightelf/program.py`.

More behaviour:

- **Animation A/B graphics really animate**: a winged lion walks and flaps, colours change.
- **Hot-swap**: sending a new scene list while Program mode runs changes the output at once (a 1-scene list is a
  26-byte command, ~0.05 s). You don't need to re-enter the mode. Swaps every 0.5 s all landed. Each new graphic
  draws itself in over ~0.25 s.
- **A list can go live from Draw mode.** In the NYE wall test on 2026-12-20, uploading a five-scene
  list during the 2 put colour on the wall before the 1. At the later Program switch the list had already
  reached its spiral. For the midnight cue, time the list itself to finish at zero. A later switch cannot
  be relied on to hold the reveal. Verify first light separately from the command log.
- **A multi-scene playlist usually starts at its *second* scene**, then loops in order (heart → HNY → triangle →
  heart). Filmed twice on 2026-12-21: the projector doesn't reset its step timer when a list arrives. The first scene
  stays up until its own length has passed since the previous step began, even if drawings came in between, and then
  the second plays. A 25.5 s hold in slot 1 can therefore hide everything after it. Put a 0.1 s copy of the opening
  look in slot 1 and any long hold last. `show.build` does this for every list whose slot 1 is 0.5 s or longer, when
  the extra step can still be sent (`split_slot_one`). The rule is inferred from footage, not from the firmware.
- **A list starts when the list itself lands, not when the mode switch after it does.** Filmed on 2026-12-21: lists sent
  alone over a drawing appeared within 0.1 s of their landing time. Most sent with the mode switch (`program()` after a
  drawing) appeared 0.4-0.5 s before their cue time. For a hit on the beat, send the list alone.
  The whole countdown does so, and nine such looks filmed afterwards came up within about 0.2 s of their time. The first
  list after connecting sometimes waited for the switch, so the live runner adds it once per connection.
- **A finished drawing goes dark for about 0.3 s**, then shows whole 0.20-0.27 s after its last byte (12 cards, filmed
  twice). To put a drawing on a beat, land it 0.2 s early. While a list is animating, the upload itself is hidden:
  the list plays on until the drawing is nearly in. After an Animation A/B graphic it took 0.75 s,
  and a frame sent during that time was lost although the write succeeded. Leave 1 s after such a drawing.
- The *animation family* effects are a different set from Program's Animation A/B graphics, with some overlap.

### Keyframes and stacked motions

- **On-device keyframe animation works.** A 20-scene list with 0.1 s scenes plays as smooth frame-by-frame
  animation on the projector's own clock. Nothing more crosses Bluetooth after the one command (≤ 266 bytes).
  Good keyframe channels: the graphic itself, colour, size (on symmetric graphics) and rotate 0–64.
  Webcam-verified sequences are in `shows/choreo.py`.
- Values 0–127 on most motion channels are **fixed positions**, not motion, but the mapping isn't linear, 64–96
  often looks neutral, and h/v-move low values clip or wrap the graphic. Only rotate and size are reliable as
  keyframes.
- **Motions stack**: each channel at 128+ runs independently. h-move 140 + v-move 220 makes a ring orbit in 3D,
  h-flip 140 + v-flip 170 tumbles a star, draw 150 + rotate 140 draws a spiral while it spins.
- Size steps shorter than ~0.1 s blur together on camera; 0.1 s is the practical keyframe rate.
- The dots group is too faint on a wall to use.

### Program-mode point data

The point data for each Program graphic (only used here to draw preview tiles) is embedded in the vendor app and
**isn't distributed with this repo**. Scenes work without it. To extract it yourself from an APK you have:

1. Unzip the APK. The app is a uni-app (Vue) bundle: `assets/apps/__UNI__*/www/app-service.js`.
2. Search for `getPicArrayInfo`. It iterates a module-level table of `{label, arr}` groups (线条, 圆弧, …, 动画A, 动画B).
   The pictures are literal arrays of `[x, y, colour, control]` points like `[[-400,0,0,2],[-392,0,7],…]`.
   Animation A/B are index ranges into one shared array.
3. Evaluate or parse that table (for example with Node) and write
   `lightelf/data/program_graphics.json` as `{group: {"count": n, "graphics": [[[x, y, c, …], …], …]}}`, with the
   group keys from `lightelf.program.GROUPS`. `tests/test_portable.py` checks the counts if the file is present.

## 4. Drawn frames: the cnf motion block

The draw command carries 13 "cnf" values that line up with the manual's DMX channels CH4–CH16:

| cnf | Effect | Status |
|---|---|---|
| 7 | h-axis spin (0–127 position, 128–255 speed) | confirmed |
| 8 | v-axis spin: the coin flip | confirmed |
| 7 + 8 | both flipping reads as a zoom pulse | confirmed |
| 9 / 10 | horizontal / vertical scroll (128–255 circular movement) | confirmed |
| 11 | barrel warp / wave (2–255, 8 gears of 32) | confirmed |
| 4 | size: 0 full, 100 about half, 200 tiny | confirmed |
| 5 | size animation: ~30 grows from a point to full size on a loop, ~70 shrinks on a loop, ~110 pulses | confirmed (160: no visible change) |
| 6 | 2D rotation about the centre of the frame: 0–127 a fixed angle (32 = a quarter turn anticlockwise), 128–191 clockwise, 192–255 anticlockwise | confirmed |
| 12 | auto draw-on (per the manual) | **no visible effect** at 40, 100, 140, 165, 190 or 230 |

Two things to know before using these (webcam, `shows/signage.py`):

- **The horizontal scroll (cnf 9) is a carousel, not a conveyor.** The frame travels right, wraps, and comes back
  **mirrored**, travelling left. Fine for symmetric shapes; an arrow or a word points the wrong way half the time.
  Values 0–127 freeze it somewhere on that carousel (a half-folded frame), so they aren't a usable x offset.
  The vertical scroll (cnf 10) rolls the frame upwards and keeps left and right as drawn.
- **Rotation and the size animations act on the whole frame about the centre of the wall.** A small shape drawn
  off-centre orbits the centre instead of turning on the spot.

**Orientation:** on this unit +x is the viewer's right and text reads normally (checked with an arrow and a
letter). `shows/settings.py` has `MIRROR_X` for a projector that is set up mirrored.

A frame "traces in" by itself as it arrives, which works as a free reveal effect.

## 5. Brightness

There's **no real brightness control on this firmware**. The app hides its brightness slider for this device type,
and the settings block has no brightness field. It does carry per-colour R/G/B levels, honoured only in
"colour balance" mode (`cfg = 255`), and `tools/brightness.py` can write them while preserving the other persistent
settings. They didn't give a usable dimmer. For lower output use fewer, longer strokes, darker colours (blue,
purple), or more points (less dwell per point).

## 6. Verifying with a webcam

Most results above were confirmed by recording the wall, not by trusting that a command "went out" (writes are
unacknowledged):

1. `tools.webcam --record 120` in a terminal with Camera permission. The file name holds the wall-clock start epoch.
2. Run a labelled test (`tools.sampler`, `tools.program_survey`, …). Each item puts a **big number** on the wall
   first, then the look, and the tool prints the wall-clock start.
3. Pull frames at known offsets: `tools.webcam --frames FILE --at 12.5 31 …` (no camera needed), and compare
   them with the log.

Phone-camera exposure exaggerates brightness and smears motion. Judge shapes and colours from it, not intensity.

## 7. Practical bits

- **Factory reset:** hold **MENU** while powering on, for about 5 s.
- Settings (DMX address, display size, XY orientation, light mode) are persistent. Read them first and write them
  back unchanged.
- The projector keeps showing the last frame after disconnect.
- macOS `time.monotonic()` stops during sleep. For long shows use `caffeinate`, AC power, lid open and Do Not
  Disturb, and resync the wall clock (`lightelf/live.py` does this).
- Built-in effects are one ~110-byte mode command (~0.2 s). A 1-scene Program list is 26 bytes. A full
  160-point frame takes ~1.3 s. Plan cue timing around these.
- **Bluetooth speakers or amplifiers hide the projector.** While the Mac streams music over Bluetooth, its BLE
  scans miss most devices: the projector didn't show up in 25 s of scanning, then appeared straight away
  (signal -44) once the music was paused. So the client doesn't scan: `known_device` asks CoreBluetooth for
  the projector it has met before by its id (`retrievePeripheralsWithIdentifiers`) and connects straight to it,
  which worked in 2 s with music playing (it falls back to a scan after two misses). Once connected, the
  link held for a whole song (194 cues, median +0.01 s from their beats). The sound itself came out 0.46 s after
  Spotify's position; measure your own setup with `tools.latency`.
