# NYE 2026 → 2027 countdown and celebration: design notes

Files: `lightelf/show.py` (engine), `shows/nye_countdown.py` (cue list),
`tools/countdown.py` (CLI), previews in `previews/countdown/` (`contact-sheet.png`
shows every cue in order).

```
.venv/bin/python -u -m tools.countdown                                   # timeline + previews
.venv/bin/python -u -m tools.countdown --simulate --rehearse 20 --from -15 --until 5   # fake laser, real time
.venv/bin/python -u -m tools.countdown --send --address <id> --rehearse 25 --from -15 --until 12  # practise the count
.venv/bin/python -u -m tools.countdown --send --address <id> --rehearse 200   # practise the whole show
.venv/bin/python -u -m tools.countdown --send --address <id>                  # the real thing (next local 00:00:00)
```

## Version 8 · Eagle Rock

The [night runner](night-runbook.md) owns playback. Standalone countdown commands only send the visuals.
The clock below uses the Mac's local time on New Year's Eve.

| Time | What happens |
|---|---|
| 23:50 | The first marker leads into EPILEPSY WARNING with a small pair of eyes that blink once. Minute markers, cool haze and the party signature follow. |
| 23:54:33 | The hand sweeps round in four accelerating steps, tracing a blue clock rim. |
| 23:55 | One beam becomes sixteen, then a loom, a lattice and a tunnel. |
| 23:57 | The clock rises above the opening skyline, followed by the outgoing year. |
| 23:58 | Repeat the warning for the two-minute start, then the chip clock, lightning, ticking dial and party seal. |
| 23:58:36 | Large 2026! clears for a small italic *not for long* at 23:58:39.50. |
| 23:58:40.48 | The five-second Spotify fade starts on the wired 60 ms setting. |
| 23:58:45.54 | GATHER ROUND. lands at the start of 15 seconds of silence. |
| 23:58:49.34 | NYE COUNTDOWN appears, followed by SHOW INCOMING. at 23:58:53.14. |
| 23:58:57 | Three seconds of darkness lead to the 1:00 marker. |
| 23:59:00.54 | The recording starts. The minute clock ticks through 0:59, 0:58 and 0:57. |
| 23:59:03.70 | The chopped vocal assembles the mark. A house lights up on the home line. |
| 23:59:30 | 30, 29, 28 in the same thin blue ring, one per second. The frame closes around the A-Knot. |
| 23:59:40 | The question, blackout, then ten digits. The last three grow and hold still. |
| 00:00 | Out of 0.56 s of darkness, a spinning seven-colour wheel hits the kick. A single white sunburst from +0.3 to +0.4 s gives way to colour, spokes and a spiral. The next three bars open and contract before HAPPY NEW YEAR. |
| 00:00:16 | YOU MADE IT ANOTHER YEAR, then ALHUMDILLAH in gold. Two vocal accents answer the speedometer in the verse. |
| 00:00:33.46 | Red and gold ignition, a rocket, a crescent moon and the A012 calendar countdown. |
| 00:00:43.19 | Ten dancers in two staggered rows, then DANCE! |
| 00:00:49.44 | THE REAL FIREWORKS / ARE BEHIND YOU! A yellow U-turn gives the direction. Leave the wall to a blue horizon and two drifting ribbons. |
| 00:01:06.53 | Two hearts meet above HELLO. GO HUG YOUR MATES follows. |
| 00:01:17.59 | Violet flare, iris, IT'S THE NEW YEAR! and YEAH BOI, then a beam vortex. |
| 00:01:30.94 | OI! BACK HERE, the A046 hexagon tunnel, YOUR TURN... and darkness before the audience response. |
| 00:01:41.17 | The audience prompt holds still for five clear seconds before MEOW starts drawing. |
| 00:02:01.73 | Rainbow A-Knot, a gold volley and two shells above the skyline. |
| 00:02:21.69 | The crowd jumps before WOOOO. The repeated sample cues a cube, a hexagon tunnel and a spiral before the palm chip flips to 2027. |
| 00:02:56.29 | Credits with the Claude spark, centred official lettering and ChatGPT blossom. |
| 00:03:13.04 | Two small cards carry the anonymous parenthetical credit across the sparse drum break. |
| 00:03:22.35 | Gold pinwheel, rainbow chase and gate. |
| 00:03:26.69 | Six personal thank-you cards include the prep pair, DJs, two decks and a red heart. |
| 00:03:46.29 | BIG THANKS TO introduces the funding credit. |
| 00:03:49.64 | The funder's name sits below the blue logo for 4.35 seconds, followed by FOR FUNDING THE PARTY at 00:03:53.99. |
| 00:03:57.19 | A pair of green eyes appears above AND ALL OF YOU. |
| 00:04:00.54 | A roaring lion and a small FOR sit above SAFARI in gold block capitals. |
| 00:04:03.90 | A pair of paw prints tops OUTFIT EFFORT. |
| 00:04:07.29 | The full party title and mark return. |
| 00:04:10.85 | THANKS FOR CELEBRATING HERE stays up through the last notes. |
| 00:04:16.77 | The wall goes dark as the recording ends. Leave ten seconds of silence. |
| 00:04:23 | The visuals unlock. The rehearsal sends power-off here and stays open for the music. |
| 00:04:26.77 | Spotify starts Firefly by Mura Masa and Nao in the NYE ’26 playlist with a three-second fade-in. |

The live take's first kick is at 59.460 s. Other returns fall at 92.92, 137.05, 181.19 and
261.81 s in the file. The repeated vocal phrases at 117.74, 123.26 and 128.78 s were matched
by waveform correlation. The speed loop repeats at 214.53, 217.29 and 220.05 s before doubling.
The complete event title comes from `PARTY_NAME`. The final card thanks the audience.
For the six personal cards set `NYE_THANKS = (("PREP A", "PREP B"), ("DJ A", "DJ B"), "GUEST")`
in the ignored `shows/settings_local.py`. Append 🐍 to the first prep name to draw a coiled snake beside it.
An optional fourth entry gives the funder's name. The show draws `logos/funder.svg` in blue above it
when available. BIG THANKS TO replaces the standalone heart. Leave at least three clear seconds
for the name before the next transmission.
Use short first names and check that the next send starts at
least two seconds after each card lands. The previews and local cue logs include the names.
With `NYE_THANKS = None` the longer fireworks encore fills the same time.
The schedule above includes `NYE_SAFARI = True` in local settings. This moves fireworks, the year
and the last two haze effects earlier to give the illustrated audience thanks three readable cards.
The final party title and playlist return stay on the same clock in either version.
Private vocal fragments use the `brake` and `gear` keys in `NYE_CAPTIONS` in `shows/settings_local.py`.
Without captions, the speedometer carries those two beats.
The private logos are `logos/claude/claude-spark.svg`, `logos/claude/claude-wordmark.svg`
and `logos/chatgpt/blossom.svg`, a laser outline traced from the Mac app icon.

The [Times Square schedule](https://www.timessquarenyc.org/nye/nye-live) inspired the visible final
minute and two waves of celebration. [Ed Warren on the Madison Square Garden rave](https://edm.com/interviews/skrillex-fred-again-four-tet-msg-rave-how-ed-warren-designed-lighting-lasers/)
inspired the single-colour sheet and a different reveal on each drop.

### Preview and verification

```bash
.venv/bin/python -m tools.render_video --countdown-audio --from -600 --until 263 --fps 12 --out renders/Midnight-2027.mp4 --cues-json renders/Midnight-2027.json
.venv/bin/python -m tools.render_video --countdown-audio --haze --from -74.46 --until -49.45 --fps 12 --out renders/NYE-invitation.mp4
.venv/bin/python -m tools.render_video --countdown-audio --haze --from -60 --until 263 --fps 12 --out renders/Eagle-Rock-Live-Haze.mp4
.venv/bin/python -m unittest tests.test_countdown tests.test_nye_audio tests.test_live
```

The full preview has silence where the party playlist runs. Midnight is at 10:00 in that video and
1:00 in the haze version. The preview models the completed frames. The projector can start tracing a
drawing while the data is arriving. Haze density and firmware animation speed are approximations.

Keep direct and reflected beams out of guest areas. Check the entire scan envelope, including moving
effects and the projector startup sequence, and rehearse the emergency stop before admitting guests.
See [HSE guidance](https://www.hse.gov.uk/pubns/indg224.htm).

### Timing on the projector

The Mac schedules each transmission to finish on its cue. Program lists step on the projector in
tenths of a second. Song patterns round each boundary and restart every one or two bars. A list starts at
its second scene. Chained lists skip the redundant mode switch. The countdown uses only the Line
family for native effects to avoid family title cards. Before midnight the palette stays white, blue,
cyan and violet.

## Engineering notes / unknowns

- **The midnight switch.** Load the five-scene list while the last 2 is on the wall. At T−1.588 s the upload begins. The 1 lands at T−1, the blank frame at T−0.56 and the Program switch at zero. This leaves 68 ms beyond the 300 ms inter-command gap for the final switch. The first played scene is slot two. The last spiral has a long hold so the accent cannot immediately repeat if the next cue is late. A missed preload or disconnect requires a complete list and switch, which can delay or skip the hit. Verify this split send and the actual first light on the projector before relying on it.
- **Frames after built-ins.** Keep the default direct transition for this score. A draw sent after the projector reported animation mode did display on 2026-12-17. The optional `--draw-mode-switch` adds an extra command that overruns several cues, including the first greeting.
- **Motion values are educated guesses.** The cnf indices are documented, but exact speeds (150 vs 230), how warp and scroll look, and how the combos (tumble, chaos) look have not been seen on this unit. Check them in rehearsal and adjust the dicts in `shows/nye_countdown.py`.
- **Rehearsal checks.** Watch for any colour during 2, 1 or the blackout. The local simulation models a Program change at command completion. Measure actual motion, brightness and timing against the recording on a supervised wall test. A012, A046 and the cube use still photographs in the simulation.
- **Connection.** The tool connects 45 s before the first cue (`--connect-lead`) and keeps the link open. If it drops, it reconnects and continues with the next cue that can still land on time. On a mid-show restart it re-sends the current look first if there is time.

## History

* **v1 (2026-12-17, rehearsed on the laser):** six minutes, 60 cues, all landed within 0.04 s. The host liked the
  multi-colour 2027 wave, the false finale → starburst → build → HAPPY NEW YEAR → 2027 ending and every A-Knot
  look. Static sunset and sunrise drawings were removed ("simplistic and tacky"), and so was all Christmas content
  (family title cards: see [FINDINGS.md](FINDINGS.md)).
* **v2:** fourteen minutes; The Gathering for haze (line, ring, eyes, the name), ARE YOU READY, four firework
  volleys, the credits.
* **v3:** the reel. The pulse, the cool palette before midnight, beams that multiply, the half-second
  of black before zero, the wall show. The Gathering, the false finale, the finale and the credits are kept; the
  volleys of drawn fireworks, the warm Act I and the "ten digits, ten looks" count are gone.
