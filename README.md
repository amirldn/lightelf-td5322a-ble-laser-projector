# Light Elf (LightElf) TD5322A BLE laser projector: Python control from a Mac

Control a cheap **"Light Elf" Bluetooth laser projector** from your Mac using Python. You can draw your own
shapes and text, play any of the projector's built-in animations, and run fully timed light shows. This includes
a New Year's Eve countdown that lands every cue on the second.

**[See the gallery →](https://amirldn.github.io/lightelf-td5322a-ble-laser-projector/)**

| | | |
|:-:|:-:|:-:|
| ![Spiral spinning](docs/media/spiral-spin.webp) | ![Big cat, kangaroo, horse and more](docs/media/animals.webp) | ![3D cube](docs/media/cube-3d.webp) |
| Built-in graphic + spin | Built-in animations | A rotating 3D cube |
| ![Star pulsing](docs/media/star-pulse.webp) | ![Happy New Year](docs/media/happy-new-year.webp) | ![Sine wave](docs/media/sine-wave.webp) |
| Zoom pulse + colour cycling | Built-in "Happy New Year" | A line effect |

*All clips are real webcam footage of the projector on a wall, controlled by this code.*

### The shows, previewed in haze

Two complete shows built with this code, rendered by `tools/render_video.py --haze`. The renderer draws every
beam from the projector through a hazy room to the wall, the way the shows will look at a party. These are
simulations of what the code sends, not footage, and they're silent here.

| | | |
|:-:|:-:|:-:|
| ![Countdown: ARE YOU READY](docs/media/show-countdown-ready.webp) | ![Countdown: midnight](docs/media/show-countdown-midnight.webp) | ![Countdown: rainbow 2027](docs/media/show-countdown-2027.webp) |
| Countdown: *ARE YOU READY?!* | 2, 1, half a second of black, midnight | The rainbow 2027 |
| ![Delilah: a drop](docs/media/show-delilah-drop.webp) | ![Delilah: the last drop](docs/media/show-delilah-the-drop.webp) | ![Delilah: the outro credits](docs/media/show-delilah-credits.webp) |
| Music show: drop one | The last drop, the first rainbow | The outro thanks the artists |

**Full previews** (silent):
- **[The New Year's Eve countdown, 14 minutes](https://amirldn.github.io/lightelf-td5322a-ble-laser-projector/#shows)**
- **[The music show to *Delilah (pull me out of this)*, 4 minutes](https://amirldn.github.io/lightelf-td5322a-ble-laser-projector/#shows)**

The music show is choreographed to the song by Fred again.. and Delilah Montagu (see
[Credits](#credits-and-licence)). Play the song alongside the preview to see it in time. The previews leave out the
song and its lyrics: with your own copy and a lyrics file in `music/`, the vocal lines appear on the wall too.

---

## Contents

1. [What you need](#1-what-you-need)
2. [Install](#2-install)
3. [Find your projector](#3-find-your-projector)
4. [Draw your first picture](#4-draw-your-first-picture)
5. [Play built-in animations](#5-play-built-in-animations)
6. [Run a show](#6-run-a-show)
7. [Troubleshooting](#troubleshooting)
8. [How it works](#how-it-works)
9. [Safety](#safety)

---

## 1. What you need

- **A Light Elf projector.** These are sold under many brand names. If the phone app it came with is called
  **Light Elf** (灯控精灵), it's probably this type. The one this was built and tested on reports itself as
  `TD5322A_V3.1.2BLE` (device type 0, firmware version 4).
- **A Mac** with Bluetooth. Linux should work too, but it hasn't been tested.
- **Python 3.10 or newer.**
- **Close the Light Elf app on your phone** while you use these tools. The projector only accepts one
  Bluetooth connection at a time.

## 2. Install

```bash
git clone https://github.com/amirldn/lightelf-td5322a-ble-laser-projector.git
cd lightelf-td5322a-ble-laser-projector
python3 -m venv .venv
.venv/bin/pip install bleak pillow
```

Check that everything works. These tests run offline, with no projector needed:

```bash
.venv/bin/python -m unittest discover -s tests -t .
```

> **Run the tools from Terminal, iTerm or a similar terminal app.** macOS gives Bluetooth access *per app*.
> The first time you run a tool, macOS asks whether your terminal may use Bluetooth: click **Allow**.
> If Python crashes or never finds the projector, go to **System Settings → Privacy & Security → Bluetooth**
> and switch your terminal on.

## 3. Find your projector

Switch the projector on, then:

```bash
.venv/bin/python -u -m tools.probe
```

This lists nearby Bluetooth devices. Look for a name like `TD5322A_...BLE`. On a Mac the address is a long ID like
`AAAAAAAA-BBBB-CCCC-DDDD-EEEEEEEEEEEE`. Copy it, because every other command needs it. In the examples below,
replace `<address>` with it.

If you can't tell which device it is, run `tools.probe --diff`. It scans with the projector on, asks you to
switch it off, scans again, and shows what disappeared.

Then check that the projector talks to us. This is read-only: it asks for its status and doesn't switch on the laser.

```bash
.venv/bin/python -u -m tools.probe --address <address>
```

You want to see `Challenge OK: True` and `device_type=0`.

## 4. Draw your first picture

Point the projector at a wall, away from people, then:

```bash
.venv/bin/python -u -m tools.draw --send --address <address>
```

You should see a red spark, then the text "hello from claude". Without `--send`, the tool only writes preview
images to `previews/`, so you can check a drawing before lighting anything.

Try your own text and colours:

```bash
.venv/bin/python -u -m tools.draw --send --address <address> --message "HAPPY NEW YEAR" --text-color cyan
```

Draw a logo from an SVG file and let the projector spin it like a coin:

```bash
.venv/bin/python -u -m tools.logo --send --address <address> --svg my-logo.svg --color cyan --motion coin
```

Motions: `coin`, `flip`, `zoom`, `scroll_x`, `scroll_y`, `warp`. See [DRAWING.md](docs/DRAWING.md) for
which logos work well (simple outlines, under about 160 points).

## 5. Play built-in animations

The projector has hundreds of built-in graphics and animations. There are two ways to play them.

**Program mode (recommended)** picks any graphic directly, adds motion, and switches cleanly:

```bash
# a prowling big cat
.venv/bin/python -u -m tools.program --address <address> animation_a:34

# a spiral, spinning fast with cycling colours
.venv/bin/python -u -m tools.program --address <address> arcs:19 --rotate 200 --flow 140

# a slideshow: 5 seconds each
.venv/bin/python -u -m tools.program --address <address> --seconds 5 animation_a:2 animation_b:11 lines:38
```

| Group | Graphics | What's in it |
|---|---|---|
| `lines` | 0–51 | beam fans, stars, polygons, waves |
| `arcs` | 0–51 | circles, spirals, flowers, rings |
| `bright_dots`, `dots` | 0–25 | dotted shapes |
| `christmas` | some of 0–77 | includes 76 "Happy New Year", 70 "Time Flies" |
| `animation_a` | 0–50 | **animated**: animals, birds, figures, lightning, a whale, 3D shapes |
| `animation_b` | 0–13 | **animated**: dancers, sparkles, 3D cubes, a swirl |

Motion options: `--rotate`, `--zoom`, `--flow` (colour cycling), `--hflip` / `--vflip` (tumble / coin flip),
`--hmove` / `--vmove` (drift), `--wave`, `--draw` (draws itself in), `--size`, `--color`.
Each takes a value from 0 to 255, where about 140 is slow and 250 is fast.

![Instant switching between graphics](docs/media/instant-switching.webp)

**Keyframed animation the projector plays by itself.** A Program scene list holds up to 20 scenes, each as short
as 0.1 s, and the projector steps and loops it on its own clock. Send it once and you get real frame-by-frame
animation at up to 10 keyframes a second, with nothing streamed over Bluetooth. Ready-made sequences live in
[`shows/choreo.py`](shows/choreo.py); play them with `seq:NAME`:

```bash
.venv/bin/python -u -m tools.program --address <address> --seconds 8 seq:heartbeat seq:warp seq:firework
```

| | | | |
|:-:|:-:|:-:|:-:|
| ![Heartbeat](docs/media/seq-heartbeat.webp) | ![Ripple](docs/media/seq-ripple.webp) | ![Warp](docs/media/seq-warp.webp) | ![Firework](docs/media/seq-firework.webp) |
| `seq:heartbeat` lub-dub | `seq:ripple` rings bloom out | `seq:warp` hyperspace jump | `seq:firework` launch, burst, fade |
| ![Kaleidoscope](docs/media/seq-kaleidoscope.webp) | ![Polygon morph](docs/media/seq-polygon-morph.webp) | ![Orbit](docs/media/stack-orbit.webp) | ![3D tumble](docs/media/stack-tumble3d.webp) |
| `seq:kaleidoscope` | `seq:polygon_morph` | ring orbiting in 3D (`--hmove 140 --vmove 220`) | star tumbling (`--hflip 140 --vflip 170`) |

The last two are a single graphic with **two motions stacked**: every motion channel runs independently, so
combinations make looks none of them makes alone. Also try `seq:tick_tock`, `seq:strobe_cuts` and
`seq:spiral_breath`.

**Effect families** are the pre-made shows from the phone app (`line`, `animation`, `christmas`, `outdoor`, 1–50 each):

```bash
.venv/bin/python -u -m tools.effects --address <address> --seconds 6 line:25 line:46
```

> ⚠️ Switching to a **different** family (e.g. from `line` to `animation`) always flashes that family's title card,
> such as "线条 Line" or "Merry Christmas", for a second or two. Program mode never does. Stay in one family,
> or use Program mode.

## 6. Run a show

Shows are lists of timed cues. Try them on a **fake laser** first: these runs print what would happen and need no projector.

**The New Year's Eve countdown** starts ten minutes before midnight. Haze sheets and a ticking
clock build into a cool-colour count, a spinning colour wheel at midnight, then fireworks and the party chip.
The [night runner](docs/night-runbook.md) can fade Spotify into the Eagle Rock performance of
*Places to Be* so the first kick lands at midnight. The commands below run the visuals alone.

```bash
.venv/bin/python -u -m tools.countdown                                  # timeline + preview images
.venv/bin/python -u -m tools.countdown --simulate --rehearse 30         # watch it on a fake laser, midnight in 30 s
.venv/bin/python -u -m tools.countdown --send --address <address> --rehearse 200   # real laser, midnight in 200 s
```

**The all-night set** keeps the laser off until 21:30, opens with a short warning and quiet haze, and runs
until 05:00. Synced track visuals are eligible from 22:30.

```bash
.venv/bin/python -u -m tools.night --simulate --speed 60 --at 23:50     # 60x speed, starting at 23:50
.venv/bin/python -u -m tools.night --send --address <address>           # the real thing
```

**On the night itself**, follow [docs/night-runbook.md](docs/night-runbook.md): the afternoon checks, the start
command and what to do when something goes wrong.

While the night runs, press: `n` next look · `h` hold · `b` go big · `m TEXT` show a message ·
`p` pause (dark) · `r` resume · `!` panic (laser off). Steer the set list too: `e 1`–`e 5` pins the energy
(`e auto` gives it back to the night), `f haze` plays only beams in the haze (also `f shapes`, `f logo`, `f auto`),
`s blade_storm` plays a scene now, `sig off` stops the signage.

**Make it yours:** copy your party name and logo location into `shows/settings_local.py`, which is gitignored:

```python
PARTY_NAME = "SAM'S NYE PARTY"
LOGO_DIR = "/path/to/your/logos"
LOGO_MARK = "my-logo.svg"
```

Without a logo, the shows draw a placeholder knot.

**Fit it to your wall.** Projector far from the wall, or tilted? `tools.calibrate` puts a test pattern up
(a box around the show area, a cross in the middle, an arrow pointing up) and lets you shrink, move, rotate and
keystone it: `.venv/bin/python -u -m tools.calibrate --address <id> --interactive`, then type `size 60`,
`kv 0.1`, `save`. `size` is the projector's own display size, so it shrinks everything, built-in graphics too,
and stays sharp; position, rotation and keystone straighten our own drawings. Saved to `calibration.json` (your
room, not in git), and every show uses it from then on.

**Follow the music.** Play Spotify on the same Mac and the night follows it: when a song that has a show starts
(`shows/songs.py` lists them by Spotify track id, or matches title and artist), that show takes over the wall in
time with the song, from wherever the song is, through skips, scrubs and pauses. The set list fills in between
songs; only the countdown outranks a song.

```bash
.venv/bin/python -u -m tools.night --send --address <id> --spotify
.venv/bin/python -u -m tools.night --simulate --speed 1 --play run --at 22:30   # try it: fake laser, fake Spotify
.venv/bin/python -m lightelf.spotify                                           # just print what Spotify is playing
```

It reads the Spotify desktop app directly (macOS asks once whether the terminal may control Spotify), so no
Spotify account setup is needed. Spotify's **Mix** (DJ-style transitions) and crossfade work. Mix ends each song early (Spotify then reports it
14-33 s shorter), so its show plays until the next song takes over; that one joins a few seconds in, synced to
Spotify's position, and the log notes each "Mix handover". Spotify's position stays the song's own time under Mix
(checked with a microphone against the MP3), so the shows stay in time; Mix may also speed a song up a little to
match tempos, and the show follows. Measure how late the sound reaches the room with `.venv/bin/python -m tools.latency` while a song with a show
plays (it listens with the Mac's mic; needs `pip install sounddevice`) and pass the result as `--audio-latency`:
a Bluetooth amplifier measured 0.46 s.
The show must be made for the same version of the track. The registry automatically picks up Spotify IDs from
all saved `music/playlist/*.json` exports when title, artist and full duration match within 1.5 s. An exact ID
or a local-file URI with a matching original length may end early (Mix); the cues still use Spotify's own
position. Live Spotify also accepts a previously unseen stream ID with a unique, edition-aware title and artist
match and a trim of at most 60 s / 35% of the track, whichever is smaller. It logs that as an unverified possible
Mix trim, rather than permanently trusting the ID. Longer versions, explicit different edits and ambiguous
matches do not get this exception. A full-length exact match learns the ID for the current run. No catalogue or
file lookup happens in the live cue loop: playlist exports and optional local MP3 tags are loaded up front.
Spotify is read in the background, so a slow or hung Spotify never delays a cue, and a song survives a few
seconds of unreadable answers. Refresh playlist exports when tracks are added (`python -m tools.playlist fetch
<playlist link>`) for the strongest version checks. Run `.venv/bin/python -m tools.playlist identities`
before a rehearsal to audit Mix matching for all loaded scores. New `tools.lite --new` imports use the
MP3 title/artist tags even when no playlist export is available and only register catalogue IDs with a
matching full length.

**Run it from your phone.** Add `--console` and the night serves a control page for Safari on your phone:

```bash
.venv/bin/python -u -m tools.night --send --address <id> --spotify --audio-latency 0.46 --console
.venv/bin/python -u -m tools.night --simulate --speed 1 --play run --at 22:30 --console   # try it first
```

The night prints an address with a key on it (`http://your-mac.local:8027/?k=...`). Open it once on the phone,
on the same Wi-Fi; the key is then kept, and Share → Add to Home Screen gives it an icon. Nobody on the Wi-Fi
gets in without the key (it lives in `logs/console-token`: delete that file for a new one). The first time,
macOS may ask whether Python may accept incoming connections: allow it. The page shows:

- **Live**: a picture of what's on the wall and what it is, the song playing, where the show is in it ("bar 33,
  drop 1"), whether its cues are landing in time, a sound-delay nudge (±0.02 s) and a switch to stop following
  Spotify. Below: the set list's energy (auto or 1–5), which looks play (everything, haze, shapes, logo),
  signage on or off, next look, hold, go big, go dark, and the next timed cue. Switching the laser off takes a
  one-second press.
- **Scenes**: put a message on the wall, or play any scene now. Scenes saved for after midnight ask first.
- **Claude**: ask Claude Code for changes ("keep it calm for the next half hour", "the laser feels late on this
  song"). It can steer the wall at once and edit the shows; edits reach the wall when you tap **Apply changes**,
  which checks every show still builds and only then restarts the night in place, keeping its midnight and your
  settings. It refuses within 5 minutes of the countdown. Claude Code must be signed in on the Mac
  (`claude auth login`). Treat the console's key like a password: whoever holds it can have Claude edit this repo
  and run the result on your Mac (it can only edit `shows/` and `tests/`; anything else is refused). The page is plain
  HTTP, so only use it on a Wi-Fi network you trust.
- **Room lights**: switch the room's Govee lights off and back on (below).
- **Log**: the last looks and the night's log.

Every button sends the same keys as the terminal, so nothing from the phone can cut into a timed cue or the
countdown.

**Room lights (Govee).** For manual control from the Govee app, set `GOVEE_AUTO = False` in
`shows/settings_local.py` or pass `--govee off`. This skips both switching and scheduling.
An explicit `--govee on` enables real control for one run.

For automatic control, list the room's Govee lights in `shows/settings_local.py` (`GOVEE_LIGHTS`: Bluetooth
name → label; `GOVEE_MUSIC_BOX` and `GOVEE_MUSIC_BOX_LIGHTS` if a Music Sync Box drives some of them) and the
night switches them off 4 minutes before the countdown's lock window and back on 30 s after it, outside the window
so the countdown has the Mac's Bluetooth to itself: a run that stalls on a light is stopped after 150 s, well before
the countdown, and an "on" that misses lights tries once more a minute later. `govee off` / `govee on` (or the
console's buttons) do it by hand, but not in the 5 minutes before the countdown. Off records each light's state first, so on wakes only what was lit, in the scene it was showing; the box
goes off first (its lights go off with it) and comes back last. A simulation only says what it would do, unless
`--govee on`; `--send --govee off` leaves the lights alone. By hand, from a Terminal tab:

```bash
.venv/bin/python -u -m tools.govee status      # read every light, change nothing
.venv/bin/python -u -m tools.govee off         # ...and on
```

**Switch the laser off** when no night is running: `.venv/bin/python -u -m tools.off --address <id>`.

**Signage.** Every now and then the night plays wayfinding: to a "draw yourself" board and to a take-home chip for
each guest (`shows/signage.py`). Say where they are, in the same file, or switch it off:

```python
DRAW_BOARD_SIDE = "right"                  # as you face the wall: "left", "right" or "none" (no arrows)
DRAW_BOARD_LOCATION = "BY THE WINDOW"
CHIP_SIDE = "left"                         # also "behind"
CHIP_LOCATION = "BY THE FRONT DOOR"
SIGNAGE = False                            # no signage at all
```

Every line it says is in `SIGNAGE_TEXT` (`shows/settings.py`); override only the ones you want to change.

**A show synced to a song.** `shows/delilah.py` is written bar by bar to *Delilah (pull me out of this)* by Fred
again.. and Delilah Montagu (see [Credits](#credits-and-licence)). It is led by pictures: one line figure
(`shows/illustrate.py`) lives the song, from a cage, up a rope out of a hole, through a line that settles into a
slow swell, to two hands touching and a dance floor, and every sung line gets its picture as its word is sung
(`python -m shows.delilah --pictures` lists them). The beams never stop moving and the arrangement changes every
half bar to a bar in the drops. Each build speeds up into a strobe and a ¾-second blackout before the drop, and the
rainbow is saved for the last drop. The outro thanks the artists by name. The projector steps each look on the beat by itself (Program-mode
lists snapped to the song's 134 BPM grid), and a new look lands every half bar to two bars.

Bring your own copies, both gitignored: the song at `music/delilah.mp3`, and the lyrics at
`music/delilah-lyrics.txt`. For the lyrics, paste the song's page from a lyrics site such as Genius as it is: the
`[Intro]` / `[Drop]` / `[Refrain]` headers place each line; a line's key word is then drawn inside its picture.
Without the file the pictures are the same and the only words are the song's title. The Mac plays the song and the laser follows on the same clock:

```bash
.venv/bin/python -u -m tools.music --simulate                           # the song + a fake laser
.venv/bin/python -u -m tools.music --send --address <address> --audio-delay 0.2   # Bluetooth speaker lag
.venv/bin/python -u -m tools.render_video --song delilah                # preview video with the song
```

A second one, `shows/run.py`, is written to *Run!* by MPH, featuring Chris Lorenzo & EV: the sung lines write
themselves in as they are sung, and the count into each drop lands a number on every counted syllable. It wants
`music/run.mp3` and `music/run-lyrics.txt`; add `--song run` to either tool.

**A show for any song, automatically.** For the rest of a playlist there is a lighter tier: put the song at
`music/<slug>.mp3` (and its lyrics page at `music/<slug>-lyrics.txt` if you like) and run
`.venv/bin/python -u -m tools.lite --new <slug> --render`. It measures the tempo, downbeat, drops and vocal
phrases, builds a show from the look library (pictures and words on the sung lines, risers and blackouts into the
drops, credits at the end), checks it and renders a preview. `--all` does every song in `music/` that has no show.
It needs `pip install librosa` once.

To score one by hand instead, measure its grid first:
`.venv/bin/python -u -m tools.beatgrid your-song.mp3` prints the tempo, the first beat and a per-bar bass / mids /
highs map, where the drops and breakdowns stand out.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `Python quit unexpectedly` / scan finds nothing | Give your terminal Bluetooth permission (see [Install](#2-install)), and run from a real terminal app. |
| Projector not in the scan | Close the Light Elf app on your phone, or switch the phone's Bluetooth off. |
| First status query gets no reply | Normal: it retries automatically. |
| Flashing colours, stray lines, rattling noise | Something sent data too fast. Unplug the projector for a few seconds. The tools here are paced to prevent this. Don't lower the delays. |
| Projector stuck in a weird state | Factory reset: hold **MENU** while switching it on, for 5 seconds. |
| "Line" / "Animation" title appears | You switched effect family. Use Program mode instead (see step 5). |

## How it works

The projector is a Bluetooth Low Energy device. Commands are short hex strings with marker bytes around them.
A drawing is a list of up to about 160 points (x, y, colour), which the projector traces over and over with its mirrors.

![The colour channel, swept from 0 to 240](docs/media/colour-channel.webp)

The most useful lessons from working on real hardware:

- **Send slowly.** Use 20-byte Bluetooth writes about 30 ms apart, with at least 0.3 s between commands.
  Faster sending, or streaming frames back to back, corrupts what the projector draws.
- **Animate with the projector's own motion, not by streaming.** Send a picture once, then let the projector
  spin, zoom, flip or wave it. It's smooth because the projector does the work.
- **Program mode is the best way to play built-in content:** no title cards, instant switching, and full motion control.

Read more:
- **[docs/FINDINGS.md](docs/FINDINGS.md)**: everything learned about the hardware, including speed limits, title cards,
  Program mode channels and colours, and testing with a webcam.
- **[docs/DRAWING.md](docs/DRAWING.md)**: how to design drawings that look good: point budgets, text, gradients, and
  designing for haze.
- **[docs/show-craft.md](docs/show-craft.md)**: what makes a laser show good (sourced from show designers, laser
  artists and the big NYE countdowns) and how each principle is applied on this hardware.
- **[docs/countdown-design.md](docs/countdown-design.md)** and **[docs/night-design.md](docs/night-design.md)**: how
  the shows were designed.
- **[The look library](https://amirldn.github.io/lightelf-td5322a-ble-laser-projector/library.html)**: every reusable
  look (383 of them: pictograms, beam patterns, text entrances, haze looks, geometry, sequences, logo looks, scenes)
  in one registry, `shows/library.py`, with a searchable gallery. Every music show and the all-night set draw from
  it; [docs/LIBRARY.md](docs/LIBRARY.md) says how to use it.
- **Claude Code skills** (`.claude/skills/`), so an AI agent can pick up where we left off:
  - [lightelf-laser](.claude/skills/lightelf-laser/SKILL.md): drive the projector safely, and find out new things
    about it (reading the vendor app, labelled webcam tests).
  - [laser-show-design](.claude/skills/laser-show-design/SKILL.md): countdowns, all-night sets, haze looks and signs.
  - [music-laser-show](.claude/skills/music-laser-show/SKILL.md): a show synced to a song, from beat grid to lyrics.
  - [laser-show-preview](.claude/skills/laser-show-preview/SKILL.md): render a show to video (in simulated haze),
    review it with timestamped notes, and diagnose sync complaints.
  - [publish-laser-repo](.claude/skills/publish-laser-repo/SKILL.md): publish code and previews without leaking
    anything private.

<details>
<summary>Project layout</summary>

| Path | What |
|---|---|
| `lightelf/protocol.py` | command builders and parsers (from lightelf_laser) |
| `lightelf/client.py` | Bluetooth client with safe pacing |
| `lightelf/art.py`, `svg.py`, `hershey.py` | drawings, SVG import, single-stroke text |
| `lightelf/native.py` | built-in effect families |
| `lightelf/program.py` | Program mode scenes |
| `lightelf/show.py`, `live.py` | the cue engine and the live all-night runner |
| `shows/` | the countdown, the night plan, and the look library: scenes, on-device sequences, haze beams, geometry, logo and type, safari |
| `tools/` | the command-line tools used above, plus the hardware test scripts |
| `docs/` | findings, drawing guide, design notes, gallery page |

</details>

## Safety

- **Never point the laser at people, animals, windows, mirrors or aircraft.** Even cheap projectors can hurt eyes.
- With a haze machine, beams become visible sheets and cones. Keep them **above head height**: aim at the ceiling or a high wall.
- Know where the power switch is. In the night runner, `!` switches the laser off.
- Check local rules before using a laser at a public event.

## Credits and licence

Built on **[aderusha/lightelf_laser](https://github.com/aderusha/lightelf_laser)** (MIT), a Home Assistant integration that
first reverse-engineered this protocol. `lightelf/protocol.py`, `svg.py`, `hershey.py`, the Hershey fonts and the effect
thumbnails in the gallery come from it, and its licence is kept in
[`lightelf/LICENSE-lightelf_laser`](lightelf/LICENSE-lightelf_laser). Thank you!

**Music.** The example music show is choreographed to *Delilah (pull me out of this)* by **Fred again..** and
**Delilah Montagu**, from Fred again..'s album *Actual Life 3 (January 1 – September 9 2022)* (2022), written by
Fred Gibson, Benjamin James Gibson and Delilah Montagu. The song and its lyrics belong to their writers and rights
holders and aren't included here: only the choreography is. Please listen to and buy the song from the artists.
The show's outro credits them on the wall.

A second show is choreographed to *Run!* by **MPH**, featuring **Chris Lorenzo** and **EV**. The same holds: the
song and its lyrics are theirs and aren't included, and the show's outro credits them on the wall.

This project: MIT, see [LICENSE](LICENSE). It isn't affiliated with the projector's maker, and the vendor app and
anything extracted from it aren't included.
