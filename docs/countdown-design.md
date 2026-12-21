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
| 23:50 | The first marker leads into EPILEPSY WARNING with a small pair of eyes that blink once. A blue ring starts to close around the minute markers, one step a minute. The markers, cool haze and the party signature follow. |
| 23:54:33 | The hand sweeps round in four accelerating steps, tracing a blue clock rim. |
| 23:55 | One beam becomes sixteen, then a loom, a lattice and a tunnel. |
| 23:57 | The clock rises above the opening skyline, followed by the outgoing year. |
| 23:57:28 | One flat sheet of light presses lower at shrinking intervals, lifts once, then drops further. It must stay well above head height. |
| 23:58 | Repeat the warning for the two-minute start, then the chip clock, lightning, ticking dial and party seal. |
| 23:58:36 | Large 2026! clears for a small italic *not for long* at 23:58:39.50. |
| 23:58:40.48 | The five-second Spotify fade starts on the wired 60 ms setting. |
| 23:58:45.54 | GATHER ROUND. lands at the start of 15 seconds of silence. |
| 23:58:49.34 | NYE COUNTDOWN appears, followed by SHOW INCOMING. at 23:58:53.14. |
| 23:58:57 | Three seconds of darkness lead to the 1:00 marker. |
| 23:59:00.54 | The recording starts. The minute clock ticks through 0:59, 0:58 and 0:57. |
| 23:59:03.70 | The chopped vocal assembles the mark. A house lights up on the home line. |
| 23:59:25.96 | Small cyan “the” and “is” frame PLACE TO BE. RIGHT HERE follows at 23:59:27.28, then the full party title and logo at 23:59:29. |
| 23:59:30 | 30, 29, 28. The ring finally closes on 28 and the frame closes around the A-Knot. |
| 23:59:35.19 | A cone of light shrinks to a thread and is gone as the bass leaves the recording. |
| 23:59:40 | The question, blackout, then ten digits. The last three grow and hold still. |
| 23:59:59.16 | A tiny white star grows out of the 1, then a blink of black. |
| 00:00 | Twenty-four rainbow beams, meeting in the middle and spinning fast, appear on the kick. The ring then bursts outwards in red and green, and two more bars lead into HAPPY NEW YEAR. |
| 00:00:11.03 | The rainbow A-Knot and 2027 pulse upright with a slight ripple before a green firework. A shorter pulse returns at 00:02:15.49 before the skyline. |
| 00:00:16 | YOU MADE IT ANOTHER YEAR, then ALHUMDILLAH in gold. Two vocal accents answer the speedometer in the verse. |
| 00:00:33.46 | Red and gold ignition, a rocket, a crescent moon and the A012 calendar countdown. |
| 00:00:42.79 | Ten dancers in two staggered rows, then DANCE! |
| 00:00:47.79 | Three rising Zs above the small two-line message “(okay lasers are taking a break)”. |
| 00:00:51.28 | GO WATCH the FIREWORKS / BEHIND YOU! with a yellow U-turn arrow. |
| 00:00:57.52 | A tiny “be back soon”. |
| 00:01:00.28 | The wall goes dark for about 14.3 seconds while the music continues. Leave the room lights under manual control. |
| 00:01:14.59 | “ok back here” starts drawing. The full phrase is visible at 00:01:15.39, 2.2 seconds before the drop. |
| 00:01:17.59 | A rotating white sunburst opens into gold and then colour on the drop. One violet sheet turns through the fresh haze for two bars, then blooms. |
| 00:01:24.19 | “ITS 2027,” sets up TIME TO HIT THE GYM at 00:01:27.64 with two cyan dumbbells. YEAH BOI follows. |
| 00:01:34.34 | The A046 hexagonal tunnel runs for five seconds, then darkness before the audience response. |
| 00:01:41.17 | The audience prompt holds still for five clear seconds before MEOW starts drawing. |
| 00:01:54.83 | Four coloured close-ups trace the A-Knot from different angles, one per bar. The wall cuts to black before the reveal. |
| 00:02:01.73 | The full A-Knot lands on the kick, twists through three stepped 3D views and gives way to rainbow beams, a gold volley and two shells above the skyline. |
| 00:02:18.29 | The sticks strike left, right and left. At 00:02:21.05 the roll accelerates through seven moving rims into petals. |
| 00:02:22.87 | WOOOO, as it is shouted, then a crowd jump, a cyan sheet and crossing beams lead into the cube, tunnel and spiral. |
| 00:02:42.07 | The green chip turns to show 2027. Two green cards read MAKE SURE YOU'VE COLLECTED / YOUR TRINKET CHIP. A miniature spinner sits beneath CHIP. |
| 00:02:57.67 | THIS LASER SHOW WAS / BROUGHT TO YOU BY, the Claude spark and lettering, then the ChatGPT blossom above “& chatjippity”. |
| 00:03:13.04 | Two small cards carry the anonymous parenthetical credit across the sparse drum break. |
| 00:03:22.35 | Gold pinwheel, rainbow chase and gate. |
| 00:03:26.69 | Six personal thank-you cards include the prep pair, DJ names in slanted cyan and gold serif capitals, twin decks and a magenta guest name above a red heart. |
| 00:03:46.29 | BIG THANKS TO introduces the funding credit. |
| 00:03:49.64 | The funder's name sits below the blue logo for 4.35 seconds, followed by FOR FUNDING DA PARTY at 00:03:53.99. |
| 00:03:57.19 | A pair of green eyes appears above AND ALL OF YOU. |
| 00:04:00.54 | FOR, gold block SAFARI and a green COSTUME EFFORTS line appear together. |
| 00:04:03.90 | The lion and two green paw prints fill the wall without more text. |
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
and the last two haze effects earlier to fit two audience thank-you cards and a final lion graphic.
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

- **Midnight.** A drawing appears 0.2 s after it lands, so the digits land 0.2 s early and the star at T−0.20. The 1 shows from T−1.25. A list at T−0.84 grows a tiny white star, which covers the upload of the 24 beams. Nothing is sent at zero.
- **Which step a list opens on.** Slot one stays up until its own length has passed since the previous step began, then slot two plays. `_on_downbeat` leads with a 0.1 s copy of the opening look, so the list opens on it either way. In the 2026-12-21 rehearsal a 25.5 s hold in slot one hid the white hit at midnight, the ring burst, all four firework shells and most of the drum roll.
- **Drawings after an Animation graphic** took 0.75 s to appear, and the card sent during that time never showed. Leave at least 1 s before the next send.
- **Frames after built-ins.** Keep the default direct transition for this score. A draw sent after the projector reported animation mode did display on 2026-12-17. The optional `--draw-mode-switch` adds an extra command that overruns several cues, including the first greeting.
- **Motion values are educated guesses.** The cnf indices are documented, but exact speeds (150 vs 230), how warp and scroll look, and how the combos (tumble, chaos) look have not been seen on this unit. Check them in rehearsal and adjust the dicts in `shows/nye_countdown.py`.
- **Rehearsal checks.** The second 2026-12-21 rehearsal showed the ring burst, shells, drum roll, “be back soon” and both credit cards on the wall. The third showed the white star, the rainbow beams, the earlier WOOOO and the ampersand card. The fourth showed the shorter 3D logo, the newer wordings, both animals and the lists after 23:58 starting on their beats. The four changed ones before 23:58 have not been filmed. Size and position get set once the projector is in its final place, not card by card. The simulator always opens a list on slot two and uses stills for A012, A046 and the cube.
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
