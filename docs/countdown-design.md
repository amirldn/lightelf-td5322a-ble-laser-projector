# NYE 2026 → 2027 safari countdown: design notes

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

## The arc

| Time | Section | Cues | Why |
|---|---|---|---|
| T-3:00 | **Act I: Into the wild** | blackout, **party-name** title tracing in (`PARTY_NAME` in `shows/settings.py`), gold **2026** coin flip, A-Knot in sunset colours with a slow wave, palm beach + bird, INTO THE WILD marquee, ostrich, eagle | Names the party first, then sets the world; the 2026 shown here is the one that melts at T-0:18. Warm, slow, one idea at a time, little motion (principle 1). The slow wave on the A-Knot foreshadows the rainbow 2027 wave in the finale. |
| T-2:00 | **Act II: The clock wakes up** | "2:00" coin flip (lands on 23:58:00), hexagon tunnel, clock at 11:59 slow-spinning, built-in clock, TIME FLIES, lightning, 6 s dark | Cool colours and geometry raise tension (5). The clock motif begins (7). Lightning cracks the mood, then a breath of darkness (3, 4). |
| T-1:00 | **Act III: The mark** | A-Knot traces in from black (lands 23:59:00), purple coin flip, cyan signature flip, colour-jump ray fan, "30" in a ring with zoom pulse, accelerating rings, red "2026" melting (warp), 3 s blackout | The host's mark is revealed by the projector's own draw-in. Energy rises cue by cue. The old year visibly melts. Darkness sets up the count (2). |
| T-0:10 | **The count** | 10 white in a blue ring (slow coin) · 9 cyan script (fast coin) · 8 green (flip) · 7 yellow serif (zoom) · 6 purple (warp) · 5 red duplex (tumble) · 4 blue in a cyan diamond (scroll) · 3 white still · 2 yellow still, bigger · 1 red still, huge | Ten different looks for 10–4, then lock-in for 3-2-1: no motion, growing scale, colour heating to red (9). Each digit is ≤45 points (≤0.42 s on the wire), so it draws itself in the half-second before its beat. |
| T+0:00 | **Release** | asterisk burst (colour jump), HAPPY NEW YEAR, gold 2027 coin flip, burst trails, peony burst (zoom), rocket, double burst (tumble), gold A-Knot | The first firework-style looks of the night (1). Blackout and stillness give way to maximum motion and colour (2). |
| T+0:52 | **Party on the plains** | balloons, party hats, willow burst (falling), twinkling stars (breather), two-line **party name** slow coin flip, **first sunrise of 2027** (bookends the sunset), sound-reactive winged lion and flamingo, seven-point star | Celebration with a breather in the middle (3). The safari story closes with a sunrise. Sound-reactive animals hand the show to the DJ. |
| T+2:04 | **False finale** | dark, end card (A-Knot + 2027), dark | It looks over (8). |
| T+2:17 | **Real finale** | surprise starburst, giant burst (fast zoom), fast burst trails, lightning, HAPPY NEW YEAR (colour jump), rainbow 2027 chaos spin | The biggest, fastest motion of the show. |
| T+2:56 | **Run-on** | sound-reactive sparkles (colour jump) | Keeps running for the party after the script ends. |

58 cues, 6 minutes. Timing headroom is tightest at the zero hit: there is 0.14 s spare between "1" landing at T-1 and the burst starting to send.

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
