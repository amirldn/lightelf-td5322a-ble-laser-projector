# Lessons from measuring a strong reference show

The reference was a 47-second home laser show clip (one artist, several heads, haze, a ~117.5 BPM track). It was
measured with `tools/video_sync.py` against its own audio, and its frames were read at 6 per second. The user had
called our first music show "very boring", and these numbers show why.

## The numbers

| Part of the clip | Lit motion | Changes / s | Notes |
|---|---|---|---|
| Scan-in (one beam multiplies) | 28.5 | 3.9 | one beam sweeps, doubles, fans out |
| Lattice (first big section) | 24.1 | 8.7 | strobe runs every 1/3 beat |
| Blackout before the drop | 8 | 1 | 0.70 s of black |
| Drop | 27.8 | 2.7 | radial star, flickering on the beat |
| Breakdown breath | 22 | 0.7 | one thin beam, still moving |
| Logo section ("wall show") | 20.0 | 5.3 | beams added round the logo one at a time |
| Blackout before drop 2 | 5 | 0 | 0.73 s of black |

For comparison, our first Delilah render measured **lit motion about 6 and about 0 changes per second in every
drop**. Its looks were correct shapes that simply sat there for whole bars.

## What it does, second by second (abridged)

- 3.2-5.4 s: a single beam appears and sweeps; it becomes 2, then 4, then a fan, then dims.
- 5.5 s: the hit, a mirrored X lattice with a hot spot, flickering on the 16ths.
- 7.5-8.4 s: a magenta tint creeps into the core (colour as an accent).
- 8.5-9.7 s: the whole lattice rotates about 30 degrees.
- 9.9-11.7 s: crosses multiply: X, double X, star with a bar; a change every ~0.3 s.
- 11.9-15.7 s: the hot spot breathes and grows.
- 15.8-16.7 s: a one-bar multicolour burst, then back to cyan.
- 16.7-18.5 s: the strobe accelerates to every 0.1 s while the beams thin to a V, then an X.
- 18.53-19.23 s: blackout. 19.3 s: drop, a dense magenta/red radial star.
- 21.9 s: the same star in blue (keep the geometry, change the colour).
- 24.4 s: a one-step gold flash ends the phrase; 24.5-25.8 s: near black, one violet beam.
- 25.9-41 s: the logo stays put; one vertical beam, then a corner beam, then the other corner, then a lattice,
  sparkle dots, a ring that cycles through a rainbow edge; strobe runs every 1/3 beat.
- 41.2-41.93 s: blackout. 42 s: drop, curtains of vertical beams in magenta, then blue. 47 s: gold flash.

## Rules distilled

1. Continuous motion inside every look.
2. A new configuration every 1-2 s, a bigger change every 4-8 bars.
3. Build by addition; take away before a drop.
4. Accelerating strobe into a ~0.75 s blackout; densest look on the downbeat.
5. Keep geometry, change colour, to make a repeat feel new.
6. Mostly blue/cyan; colour as a tint, a burst, or a gold flash.
7. Punctuate phrase ends.
8. Logo sections: the logo is still, the beams around it build.
