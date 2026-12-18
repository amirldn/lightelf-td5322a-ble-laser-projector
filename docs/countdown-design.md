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

## What the research says (and how the show uses it)

1. **Hold something back.** Start with simple looks and add effects as the show goes on. Spinning everything all the time wastes it. [Chauvet: *No Effect Before Its Time*](https://chauvetprofessional.com/tech-talk-no-effect-before-its-time/)
   → Act I is static frames and slow animals. Spin appears at T-2:00. Firework-style built-ins (bursts, rockets, burst trails) are held back entirely until after midnight.
2. **Blackout → hit → expand.** The big moment lands out of darkness, then the look widens. [Starshine: laser show guide](https://www.starshinelights.com/blogs/news/laser-lighting-show-epic-guide)
   → There are 3 s of darkness before "10". The count ends on a still "1" and the zero hit is an instant built-in burst. The look then expands to HAPPY NEW YEAR, then 2027, then fireworks.
3. **Breathers after peaks.** A calmer look after a drop resets eyes and attention, and the next peak feels bigger. Don't flash on every beat. [Ticket Fairy: movement cues for drops](https://www.ticketfairy.com/blog/kinetic-festival-lighting-without-chaos-movement-cues-for-drops)
   → The show has a 6 s dark breath at T-1:06, twinkling stars at T+1:16 and a sunrise at T+1:28.
4. **Darkness is a design element.** Black space around the laser makes it look brighter, so plan it the way you plan the lit looks. [Learn Stage Lighting](https://learnstagelighting.com/blog/how-do-you-make-lasers-look-great%2F), [Chauvet: Roland Greil](https://chauvetprofessional.com/news/roland-greil-5-lessons-in-light/)
   → There are five deliberate blackouts. The progressive "trace-in" is staged as a reveal: the A-Knot draws itself out of the dark at T-1:00.
5. **A colour story, not a rainbow.** Keep each section to a small palette. Warm colours read as connection and cool colours as tension. [Starshine laser guide](https://www.starshinelights.com/blogs/news/laser-shows-guide)
   → Act I is warm (red, yellow, green). Act II is cool (cyan, blue, white). Act III shifts to purple and cyan, then red for 2026. "Colour jump" stays reserved for the party.
6. **Lock the countdown to real time, because people notice.** London's countdown lights still had 2 s to run when Big Ben struck, and it made an FOI request. The Times Square ball is computer-timed against an atomic clock. [GLA FOI](https://www.london.gov.uk/who-we-are/governance-and-spending/sharing-our-information/foi-disclosure-log/foi-new-years-eve-2023-24-jan-2024-0), [Times Square Ball](https://www.wikipedia.org/wiki/Ball_drop)
   → Every cue is scheduled to *finish* sending on its beat, and the engine refuses cues that would overlap. The clock is checked against time.apple.com, and the show runs on the monotonic clock once it starts.
7. **A continuous countdown device.** The ball takes 60 s to drop, and London's drones count down before the bongs. Each count uses one visual language that escalates. [NPR on the ball drop](https://www.npr.org/2024/12/31/nx-s1-5235245/new-years-eve-ball-drop-times-square), [GLA: London 2024](https://www.london.gov.uk/london-rings-2024-mayors-biggest-ever-fireworks-lights-and-drone-show-over-river-thames)
   → The clock motif runs from "2:00" through the 11:59 clock face, the clock built-in, TIME FLIES and "30". Every digit in the final ten is a centred numeral drawn in one second.
8. **False finale.** Make the audience think it's over, then come back bigger. [NRPA: anatomy of a great fireworks display](https://nrpa.org/parks-recreation-magazine/2019/december/anatomy-of-a-great-fireworks-display)
   → At T+2:04 the wall goes dark and shows a quiet A-Knot + 2027 end card, then goes dark again. At T+2:17 a surprise starburst opens the real finale.
9. **Anticipation, then snap. Keep type readable.** Motion that gets a lead-in reads as deliberate. Too much motion delays comprehension. [Linearity: kinetic typography](https://www.linearity.io/blog/kinetic-typography/), [Made Good Designs: 12 principles](https://madegooddesigns.com/?p=3910)
   → Digits 10–4 each get a different motion (coin, flip, zoom, warp, tumble, scroll). Digits 3-2-1 *stop moving* and grow (white, then yellow, then red). The stillness after so much motion is the anticipation before the hit.

## The arc (version 2: The Gathering, the count, four volleys, the finale)

The show now runs **23:50:00 → 00:03:52** (117 cues, 14 min). It is longer at the *front*: seven quiet minutes
built for haze replace the random low-energy fill that used to precede the countdown. The principles are in
[show-craft.md](show-craft.md); the letters below refer to its sections.

**Motifs, each introduced early and brought back changed (A6):**

| Motif | First seen | Returns |
|---|---|---|
| **The ring** (the year, the clock, the "ball") | hour stings at 21:00 / 22:00 / 23:00 close it a notch each; T-8:20 a still cyan circle | breathes, becomes a tunnel, orbits; T-0:30 circles the "30"; T-0:24 **closes faster and faster** (iris); T+0:03 **bursts outwards** as rainbow rings |
| **The line** (a sheet of light) | T-9:45, one blue line held still for 20 s | swells, rises, turns (lighthouse), rocks (metronome), spins (blade) |
| **The A-Knot** | T-2:40 in sunset colours | T-1:00 traced in from black, then purple, cyan; gold with a halo at T+0:45; the end card; every colour at T+3:01 |
| **2026 → 2027** | T-2:49 gold 2026 | T-0:18 melts; T+0:13 gold 2027; T+2:48 the rainbow 2027 wave |
| **The name** | T-5:53 round a ring | T-2:57 the title; T+1:20 one word per beat, then whole |
| **Lightning** | T-1:13 | T+2:34, colours cycling |

| Time | Section | Cues | Why |
|---|---|---|---|
| T-10:00 | **The Gathering i: the line** | dark, a quiet "10:00" marker, dark; one blue line still for 20 s; it swells; it rises and falls; liquid sky (on-device); dark | One colour, held still, is a whole piece in haze (B10, C13). Abstraction first, numbers later (B9). |
| T-8:20 | **ii: the ring** | one cyan circle, still; it breathes (keyframed); three rings as a tunnel; the ring orbits in 3D; dark | Introduces the show's main shape as a cone of light. |
| T-7:03 | **iii: the wild is watching** | eyes open in the dark and blink; more eyes; dark; one huge pair, very close; dark; a flock crosses; a whirlwind wanders past; dark | The safari thread, as motion and darkness rather than pictures. The blink is the projector's flip on a 38-point frame. |
| T-5:53 | **iv: the name** | the party name set round a ring; the ring turns over; a spiral draws itself; dark | First words of the block, small and slow. |
| T-5:00 | **v: time starts to move** | "5:00" marker; twelve markers ticking once a second; lighthouse; metronome; a fan of beams; finger-beam chase; the sheet becomes a rotor blade; tunnel flight; the tunnel collapses | The ritual cue (D17), then the first rotation in ten minutes: each look is a little faster than the last. |
| T-3:02 | **Act I: Goodbye 2026** | five seconds of dark; the **party title** traces in; gold **2026** coin flip; A-Knot in sunset colours; rainbow arc; GOODBYE marquee; sine wave; wavy ring | Warm, slow, one idea at a time. |
| T-2:00 | **Act II: The clock wakes up** | "2:00" (lands on 23:58:00), octagon tunnel, clock at 11:59, TIME FLIES, lightning, 6 s dark | Cool colours and geometry raise tension. |
| T-1:00 | **Act III: The mark** | A-Knot traces in from black (23:59:00), purple coin flip, cyan signature flip, red 2026 melts, "30" in a ring, **the ring closes faster and faster** | The reveal, the old year dissolving, then the one legible motion towards zero (D17): the ring that has been open all night shuts. |
| T-0:20 | **ARE YOU READY?** | dark; **ARE** / **YOU** / **READY?** one word a second, each bigger and warmer; then all of it in white and red, shaking (fast warp); 2 s blackout | A DJ's build: a question the room answers out loud, then silence before the drop. Short words are few points, so each lands on its beat. |
| T-0:10 | **The count** | 10 … 4 each a different look; 3-2-1 still, growing, heating to red | Unchanged from version 1: stillness before the hit (B12). |
| T+0:00 | **Release** | asterisk burst; **supernova** (starburst, then rings blooming outwards in every colour); HAPPY NEW YEAR; gold 2027 | A stacked hit (D18). The closing ring reverses. First multi-colour of the block (A4). |
| T+0:20 | **Volley one: gold** | keyframed shells (launch, ring burst, star, sparkle) gold then red; peony; rockets; double burst; **A-Knot in gold with a halo** | Fireworks grammar: single-colour sections, a pause between (D20). |
| T+0:52 | **Volley two: cool** | shells blue then violet; row of stars; willow (release); sparkle dots (breather); **the party name one word per beat**, then whole; A-Knot viewfinder; propeller and fan built-ins; the white finish | The breather sits in the middle; the name arrives as kinetic type. |
| T+2:04 | **False finale** | dark, end card (A-Knot + 2027), dark | It looks over. |
| T+2:17 | **Real finale** | surprise starburst, giant burst, spinning pinwheel, lightning, HAPPY NEW YEAR wave, **rainbow 2027 chaos spin** (13 s), then the A-Knot in every colour over 2027 | Kept exactly as the host liked it, with five more seconds on the 2027 wave and the mark to close. |
| T+3:11 | **Credits** | dark; *this laser show* (italic serif); *was brought to you by* (joined-up script); a drum-roll of dark; a tiny spark appears, grows, **spins in** (the Claude spark, red rays and a yellow heart) and bounces; the name **Claude** on its own; the spark **takes a bow** and stands back up; a small spark over *Happy New Year* in script, on a gentle wave | A light-hearted sign-off played as film credits, 26 s. Serif and script lettering is simplified by shape (`fine_words`, the same Douglas-Peucker pass used for SVG logos), not by dropping every n-th point, so the curves survive the 160-point budget. If `logos/claude/claude-spark.svg` and `claude-wordmark.svg` exist (traced from Anthropic's press kit; gitignored, never published) the spark and the name use that artwork; otherwise a drawn spark and a serif name. The name frame is kept near 100 points and the bows near 90: on camera, the 150-point spark-plus-name lockup only ever showed part of the word at once. |
| T+3:40 | **Last look** | the A-Knot in every colour, slow coin | The last word belongs to the host's mark. |
| T+3:52 | **Run-on** | sparkles built-in (not sound-reactive, so a quiet room never goes dark) | The night's `new_year` phase then opens with the `fireworks_show` scene. |

Timing headroom at the zero hit: 0.14 s spare between "1" landing at T-1 and the burst starting to send (the
tightest anywhere is 0.10 s, inside the credits, where nothing is at stake).
The night locks the whole block (from 15 s before the first cue to 2 min after the last).

### On-device sequences used here (`shows/choreo.py`)

`liquid_sky`, `cone_breath`, `dust_devil`, `seconds_ring`, `lighthouse`, `metronome`, `finger_beams`, `blade`,
`tunnel_run`, `tunnel_fall`, `iris`, `supernova`, `volley_gold`, `volley_cool`, `crackle`. Each is one command of
at most 20 scenes that the projector steps by itself. `iris` is a one-shot: a list starts at its second scene, so
the "rest" scene sits in slot 1 and plays last (`choreo.one_shot`). It rests on a tiny ring, never a pinpoint.

## Engineering notes / unknowns

- **One cue at a time.** No streaming. The client enforces a 0.3 s gap and the engine adds ≥0.05 s on top. The busiest stretch is the final ten seconds: one ≤45-point frame per second, with ≥0.28 s of silence after each gap. This is the part to rehearse first (`--from -15 --until 12`).
- **Frames after built-ins.** The schedule assumes a draw frame replaces a running built-in effect. A draw sent after the projector reported animation mode did display on 2026-12-17. If a frame ever fails to show after a built-in, run with `--draw-mode-switch`. That sends the app's draw-mode command first; it still fits the timeline, but it may briefly flash the previous drawn frame.
- **Motion values are educated guesses.** The cnf indices are documented, but exact speeds (150 vs 230), how warp and scroll look, and how the combos (tumble, chaos) look have not been seen on this unit. Check them in rehearsal and adjust the dicts in `shows/nye_countdown.py`.
- **Zero cue.** The built-in sends a playback-clear command and then the mode command. The burst appears when the mode command arrives, which is on the beat. If the clear command briefly blanks the "1", that is a free 0.3 s micro-blackout.
- **Connection.** The tool connects 45 s before the first cue (`--connect-lead`) and keeps the link open. If it drops, it reconnects and continues with the next cue that can still land on time. On a mid-show restart it re-sends the current look first if there is time.

## Update after the first on-laser rehearsal (2026-12-17)

* All 60 cues landed within 0.04 s; nothing broke.
* **Liked:** the multi-colour 2027 wave (chaos spin + warp), the false finale -> surprise starburst ->
  build -> HAPPY NEW YEAR -> 2027 ending ("feels like a thought-out show"), and every A-Knot look.
* **Removed:** the static sunset/acacia and sunrise drawings ("simplistic and tacky"); replaced with
  A-Knot looks (sunset-gradient knot with a slow wave; viewfinder knot with a zoom pulse).
* **No Christmas content.** Title cards ("线条 Line", "动画 Animation", "Merry Christmas" = effect #1 of each
  family) flashed at random; suspected cause is the stop-picture command sent before each effect
  (the app never sends it there). A/B check: `tools/title_test.py`.
