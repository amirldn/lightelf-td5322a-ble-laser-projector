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

## Version 3: the reel

The reference is a 47-second studio beam show cut to a track, in haze: one cyan beam out of the dark, dense mirrored
lattices of blue beams, one burst of colour, a hard blackout, a radial star from a single point, then a "wall
show" in which a logo sits still while beams frame it. Its energy comes from six things. This is where each one
went (the looks live in `shows/reel.py`, so the all-night set can use them too):

| The reel | Here |
|---|---|
| **Locked to the beat** | There is no soundtrack at midnight (the DJ plays whatever), so the show keeps its own **120 BPM pulse**: a beat is 0.5 s, a countdown second is two beats, a bar is 2 s. From T-5:00 every beam look is a Program list that the projector steps by its own clock, one scene a beat (0.5 s) or two (0.2 + 0.3 s; the firmware counts in tenths). A new list lands on a bar every 8 s, which also re-syncs it. Drawn cues (digits, words, the wall show) land on the same grid. |
| **Restraint: blue, with colour as an event** | Until midnight there is only blue, cyan, white and violet: 14 minutes, tested (`tests/test_countdown.py`). No built-in effects before midnight either (they bring their own rainbow). The first other colour is the 16-beam star at T+0:01. |
| **One beam multiplies** | T-4:36: one blue sheet, turning a notch a beat. Every 8 s it multiplies: 2 (an X that scissors), 3, 5, 8, 16. The same idea carries the count: the gate round the digits gains a beam every two seconds. |
| **Mirrored lattices** | One laser head cannot cross beams from several origins, so three stand-ins: two fans drawn from the bottom corners that cross on the wall (`lattice_frame`, 16 points, flipping); finger beams alternating upright / X / lying down / cross on the eighths (`weave`); the X that opens and closes (`scissor`). Every drawn beam frame is mirror-symmetric. |
| **Hard blackout, then a star from one point** | Twice. At midnight: "1", **half a second of black**, then a white 8-beam star exactly on 00:00:00 (8 points, 0.13 s on the wire). At T+0:52: two seconds of black, then a star that grows from a point inside one beat and clicks round on the beat. |
| **The wall show: a logo framed by beams** | The A-Knot stays in the middle and its framing changes every two bars (4 s): one violet beam, beams from both bottom corners, a wavy violet outline, an X behind curtains, a ring between posts, two parabolas, and last a curtain of every colour that turns blue. Part one before midnight (T-0:54, four framings), all of it after (T+0:58). The mark is sent first in each frame, so it appears and the beams join it. |

### The arc

**23:50:00 → 00:03:52**, 130 cues. Tightest slack 0.10 s (the half-second of black before midnight).

| Time | Section | What you see | Reel idea / why |
|---|---|---|---|
| T-10:00 | **The Gathering** (kept from v2) | dark, "10:00"; one blue line held still, swelling, rising; one cyan ring, breathing, a tunnel, orbiting; eyes in the dark (now moonlit: cyan and white), a flock, a whirlwind; the party name round a ring; a spiral | One beam out of the dark. One shape and one colour at a time (B10, C13). Nothing keeps time yet. |
| T-5:00 | **The pulse** | "5:00"; twelve markers tick once a second; **one beam** turns a notch a beat; it multiplies 2, 3, 5, 8, 16; the woven lattice; the corner lattice, then denser and faster; tunnel flight at two rings a beat; the tunnel collapses | One → many → lattice, on the beat. The half-time tick hands the room the tempo before anything moves to it. |
| T-3:04 | **Act I: Goodbye 2026** | six seconds of dark; the **party title** traces in; 2026, slow coin; the A-Knot in ice colours; GOODBYE; a curtain of vertical beams; finger beams breathing on the beat; a wavy violet ring | Pictures after beams (C14: cut between the modes). Still cool colours only. |
| T-2:00 | **Act II: The clock wakes up** | "2:00" (lands on 23:58:00); octagon gates and then rings on the **eighths**; the clock at 11:59; TIME FLIES; an eight-beam star punching on every beat; lightning; 6 s dark | The pulse doubles. |
| T-1:00 | **Act III: The mark** | the A-Knot traces in from black (23:59:00), then **beams find it**: one violet beam, both corners, an X behind curtains, a ring between posts; 2026 melts (violet); "30" in a ring; **the ring closes faster and faster** | Wall show, part one. Then the one legible motion towards zero (D17). |
| T-0:20 | **ARE YOU READY?** | dark; **ARE** / **YOU** / **READY?** one word a second, each between more sheets of light (1, 2, 3 pairs: in haze a floor and a ceiling closing in); all of it shaking; 2 s blackout | Kept, with beams. One → many again. |
| T-0:10 | **The count** | 10 … 4 stand in a **gate of beams** rising from the bottom corners: 2, 2, 4, 4, 6, 6, 8 beams, still at 10 and trembling harder each second (one motion, rising); **3-2-1** alone, still, growing | Symmetry, multiplication, then stillness before the hit (B12). No red: it is still held back. |
| T-0:00.54 | **Black** | nothing | Blackout before the hit (D22). |
| T+0:00 | **Midnight** | a **white star from one point**; at +1 s a 16-beam star **in every colour**, turning; at +3 s HAPPY NEW YEAR (a slow wave, so it reads at once; the old coin flip showed it mirrored half the time); at +8 s starbursts on every bar with rainbow rings on the beats; gold 2027 | Radial star; colour as the event (A4, D18). |
| T+0:20 | **The lattice, in colour** | gold and red shells; then the looks of the last five minutes on the same pulse in every colour: the cross (a colour a beat), the fan thrown over on every beat, stars on the eighths | The reprise (A6): the audience has already learned these shapes in blue. |
| T+0:52 | **The Wall Show** | **hard blackout** (2 s); a white star explodes from a point; the A-Knot alone; six framings, one every two bars; **the party name one word per beat**, then whole; the mark in a curtain of every colour; finger beams in every colour, then blue; the white finish | The reel's second half. |
| T+2:04 | **False finale → finale** (kept exactly) | dark, end card (A-Knot + 2027), dark; surprise starburst, giant burst, pinwheel, lightning, HAPPY NEW YEAR wave, **rainbow 2027 chaos spin**, the mark in every colour over 2027 | The arc the host liked. |
| T+3:11 | **Credits** (kept) | *this laser show* / *was brought to you by*; a drum-roll of dark; the Claude spark appears, grows, spins in, bounces; its name, now **in beams from both corners** like the mark before it; a bow; a small spark over *Happy New Year* | Uses `logos/claude/claude-spark.svg` and `claude-wordmark.svg` if present (press-kit art, gitignored, never published); a drawn spark and a serif name otherwise. Frames stay near 100 points so they sit solid. |
| T+3:40 | **Last look, run-on** | the A-Knot in every colour, slow coin; sparkles built-in | The night's `new_year` phase then opens with the `fireworks_show` scene. |

**Motifs:** the ring (hour stings → T-8:20 → the iris at T-0:26 → rainbow rings after midnight); the line that
becomes a lattice; the A-Knot (ice at T-2:42, framed at T-0:54, framed again at T+0:58, every colour at T+3:01);
2026 → 2027; the name (round a ring, the title, one word per beat); lightning (T-1:12, T+2:34).

### How the pulse is sent

- `choreo.locked()` builds a list of up to 16 beat steps and rotates it, because a list starts at its second
  scene. Sixteen beats are 8 s, so a list never has to loop before the next one lands.
- `show.chain()` drops the mode switch from a Program list that follows another one. The list then takes effect
  the moment it lands and costs 0.45 s instead of 0.94 s. A list after a frame or a blackout needs about 1.3 s.
  `show.standalone()` puts the switch back when a show starts part-way through or a look is re-sent after a
  reconnect.
- The projector steps the list by its own clock, so within 8 s the beats are as exact as that clock; the Mac
  only decides when each list starts.
- Only white (0), violet (32) and blue (48) are used as Program colours before midnight: they are the ones
  verified on this unit.

## What the research says (and how the show uses it)

The principles are in [show-craft.md](show-craft.md). The ones that shape this block:

1. **Hold something back.** [Chauvet](https://chauvetprofessional.com/tech-talk-no-effect-before-its-time/)
   → Colour, built-in effects and anything firework-like wait for midnight.
2. **Blackout → hit → expand.** [Starshine](https://www.starshinelights.com/blogs/news/laser-lighting-show-epic-guide)
   → 2 s of dark before "10", half a second before zero; the star, then colour, then words.
3. **Breathers after peaks; darkness is a design element.** [Ticket Fairy](https://www.ticketfairy.com/blog/kinetic-festival-lighting-without-chaos-movement-cues-for-drops), [Learn Stage Lighting](https://learnstagelighting.com/blog/how-do-you-make-lasers-look-great%2F)
   → Eighteen blackout cues, each placed; pictures between the beam sections.
4. **A colour story, not a rainbow.** [Starshine](https://www.starshinelights.com/blogs/news/laser-shows-guide)
   → Cool until midnight, everything after, blue again to close the wall show.
5. **Lock the countdown to real time.** [GLA FOI](https://www.london.gov.uk/who-we-are/governance-and-spending/sharing-our-information/foi-disclosure-log/foi-new-years-eve-2023-24-jan-2024-0), [Times Square Ball](https://www.wikipedia.org/wiki/Ball_drop)
   → Every cue is scheduled to *finish* sending on its beat, and the engine refuses overlaps.
6. **False finale.** [NRPA](https://nrpa.org/parks-recreation-magazine/2019/december/anatomy-of-a-great-fireworks-display)
   → T+2:04: dark, a quiet end card, dark, then the surprise starburst.
7. **Anticipation, then snap; keep type readable.** [Linearity](https://www.linearity.io/blog/kinetic-typography/)
   → 3-2-1 stop moving. Words that must be read at once are never coin-flipped.

## Engineering notes / unknowns

- **One cue at a time.** No streaming. The client enforces a 0.3 s gap and the engine adds ≥0.05 s on top. The busiest stretch is the final ten seconds: one frame of at most 40 points per second (≥0.3 s spare each), then "1", the blackout and the star inside one second with 0.10 s and 0.12 s spare. This is the part to rehearse first (`--from -15 --until 12`). If the star ever lands late, delete the `blackout(-0.54, …)` line in `_count()`: the star then follows "1" with 0.57 s spare.
- **Frames after built-ins.** The schedule assumes a draw frame replaces a running built-in effect. A draw sent after the projector reported animation mode did display on 2026-12-17. If a frame ever fails to show after a built-in, run with `--draw-mode-switch`. That sends the app's draw-mode command first; it still fits the timeline, but it may briefly flash the previous drawn frame.
- **Motion values are educated guesses.** The cnf indices are documented, but exact speeds (150 vs 230), how warp and scroll look, and how the combos (tumble, chaos) look have not been seen on this unit. Check them in rehearsal and adjust the dicts in `shows/nye_countdown.py`.
- **Zero cue.** A drawn frame of 8 points (four diameters), not a built-in: it is on the wall 0.13 s after its first byte, and it lands on the beat. A frame draws while it arrives, so the star is complete at 00:00:00.00.
- **Unseen on this unit.** The beat-locked lists reuse channels that are webcam-verified (rotate 0–64, size, colour, the graphic), but these exact sequences have not been filmed. Check first: that a chained list really starts at its second scene on arrival (the downbeat should be the white step); the finger-beam row (lines 18) at rotate 32; the 2D rotation value 150 on the rainbow star; warp 60–220 on the digit gates.
- **Connection.** The tool connects 45 s before the first cue (`--connect-lead`) and keeps the link open. If it drops, it reconnects and continues with the next cue that can still land on time. On a mid-show restart it re-sends the current look first if there is time.

## History

* **v1 (2026-12-17, rehearsed on the laser):** six minutes, 60 cues, all landed within 0.04 s. The host liked the
  multi-colour 2027 wave, the false finale → starburst → build → HAPPY NEW YEAR → 2027 ending and every A-Knot
  look. Static sunset and sunrise drawings were removed ("simplistic and tacky"), and so was all Christmas content
  (family title cards: see [FINDINGS.md](FINDINGS.md)).
* **v2:** fourteen minutes; The Gathering for haze (line, ring, eyes, the name), ARE YOU READY, four firework
  volleys, the credits.
* **v3 (this one):** the reel. The pulse, the cool palette before midnight, beams that multiply, the half-second
  of black before zero, the wall show. The Gathering, the false finale, the finale and the credits are kept; the
  volleys of drawn fireworks, the warm Act I and the "ten digits, ten looks" count are gone.
