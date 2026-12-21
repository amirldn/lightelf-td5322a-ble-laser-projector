# Show craft: what makes a laser show good (and how this one applies it)

Distilled from show designers, laser artists, beam-show technique and the big NYE countdowns, then tied to what
one small RGB projector in a hazed flat can actually do (see [FINDINGS.md](FINDINGS.md): one command per look, all
motion from the projector). Each principle says where it lives in the code. Claims marked *(unsourced)* are common
practice that no page we read documents.

## A. Structure: plot it like a play

1. **One timeline, authored ahead.** The Chemical Brothers' designers place film, lights and lasers on one plan
   months ahead, and add only *one or two signature moments* on top of a simple base.
   [Dezeen](https://www.dezeen.com/2018/11/23/chemical-brothers-marcus-lyall-adam-smith-show-designers/)
   → The countdown is one cue list in acts (`shows/nye_countdown.py`). The night is built from authored **scenes**
   (`shows/scenes.py`), with single looks only as interludes.
2. **Every section has its own identity.** A show where "every song looked exactly the same" is the classic
   failure. [ProSoundWeb](https://www.prosoundweb.com/pro-production-approaches-to-cueing-the-music-with-concert-lighting/)
   → Each act and each scene keeps one palette and one or two shapes. Phases change palette.
3. **A peak is a ratio.** Dense moments everywhere "turn the exceptional state into the normal state"; a long
   night is waves, not a ramp, and relief means *fewer elements*, not a different direction.
   [Recordcase](https://www.recordcase.de/en/dj-set-dramaturgy-how-to-build-tension-and-energy)
   → `night.py` runs an energy wave inside every phase (15 minutes; 30 in the calm ones): build to a crest, land a "moment", drop to calm.
4. **Save something.** Hold the strongest looks for one climax so they land as a surprise.
   [Ticket Fairy](https://www.ticketfairy.com/blog/kinetic-festival-lighting-without-chaos-movement-cues-for-drops)
   → Multi-colour "jump", fireworks and the rainbow 2027 are tagged `reserved` and appear only after midnight.
   The countdown itself is blue, cyan, white and violet until 00:00:01.
5. **One big reveal, designed first.** Anyma's Sphere show was built around a slow wall that opens.
   [Cool Hunting](https://coolhunting.com/culture/interview-alexander-wessely-on-the-end-of-genesys)
   → Ours is the ring: it closes a step a minute, shuts at 28, drains away with the bass, and bursts outward one bar after midnight.
6. **Motif and reprise.** Sydney's golden waterfall returns every year; Henke recombines a handful of shapes.
   [Sydney NYE](https://en.wikipedia.org/wiki/Sydney_New_Year%27s_Eve) *(reprise as a rule: unsourced)*
   → Ring, horizon line, A-Knot, lightning and "2026 → 2027" each appear early and come back changed.

## B. Darkness, stillness, restraint

7. **Darkness is a material.** "Darkness—negative space—is really important"; people "want to turn everything on."
   [Vice / Nitemind](https://www.vice.com/en/article/how-to-build-a-party-out-of-nothing). Blackouts belong
   mid-piece too. [Chauvet](https://www.chauvetprofessional.com/news/bryan-barancik-musical-light/)
   → Blackout cues are first-class (`show.blackout`); every scene may hold a dark beat; the count starts from 3 s
   of black. A drawn frame traces itself in, so every return from black is a free reveal.
8. **A tiny vocabulary, sequenced.** Robert Henke's *Lumière* is circles, lines, dots and glyphs; scanners limit
   complexity and "the beauty is on the edges". [Henke](https://roberthenke.com/concerts/lumiere.html)
   → Frames stay far under the 160-point budget (haze looks 6–40 points). Fewer points = brighter, steadier.
9. **Abstraction → numbers → words.** *Lumière* moves from shapes to digits to text.
   [Ableton](https://ableton.com/en/blog/robert-henke-lumiere-lasers-interview)
   → The run-in is mostly geometry with one minute marker per chapter; seconds arrive only in the last minute.
10. **One colour, held still, can be the whole piece.** Chris Levine's *Higher Power* is a single green beam that
    is either a line or a ring. [Designboom](https://www.designboom.com/art/light-chris-levine-beams-higher-power-installation-venice-biennale/)
    → The Gathering opens on one blue line for twenty seconds. Calm scenes use one colour and one motion.
11. **Fragile to overwhelming.** Henke's audiences preferred the quiet parts. (Both Henke links.)
    → Energy 1 looks are designed as carefully as the peaks; 3-2-1 *stop moving* before the hit.
12. **Stillness sells motion.** Hold, then release on the phrase; give a breather after each big moment.
    [Ticket Fairy](https://www.ticketfairy.com/blog/kinetic-festival-lighting-without-chaos-movement-cues-for-drops)
    → Scenes go still → slow → fast. Nothing spins in the first minutes of a phase.

## C. Haze and beams

13. **Know the aerial vocabulary**: hot beams, fans, tunnels (a circle), sheets (a line), and **liquid sky**, the
    haze swirling inside a sheet. Sheets work as a "false ceiling" that can rise and fall. Haze is non-negotiable.
    [Pangolin](https://pangolin.com/blogs/news/types-of-laser-shows)
    → `shows/beams.py`, the on-device sequences in `shows/choreo.py` (blade, lighthouse, tunnel run, harp…) and the
    beat-locked beams, lattices and framed-logo looks in `shows/reel.py`.
    Slow or still planes let the haze do the moving.
14. **Graphics and aerials are different modes; cut between them, don't mix.** (Pangolin.) "Two well-chosen
    effects look better than all five at once." *(vendor help page, not read in full)*
    → A scene is either beams or a picture. One motion per look, two at most.
15. **Fog and dark beat projection.** "I'd rather fog it out, make it dark." (Vice / Nitemind.) Techno floors run
    mostly dark and often single-colour *(reported, not read in full)*.
    → Deep-night scenes are single-colour beam looks with long dark beats.
16. **Safety.** If you can't measure it, don't scan the audience; never leave a static dot or a few dots where
    people are; keep hot beams moving; white carries the most power.
    [ILDA](https://ilda.com/audiencescanningtips.htm)
    → Aim everything above head height at a wall or ceiling. Dot-beam looks always carry motion.
    No hard strobing: fastest cuts are 0.2 s and never full-frame on/off (photosensitivity).

## D. The countdown

17. **A ritual cue, then one legible motion.** Times Square plays "Imagine" at 23:55; the ball takes exactly the
    last 60 s to drop. [Times Square Ball](https://en.wikipedia.org/wiki/Times_Square_Ball)
    → "10:00" and "5:00" markers; the party title opens the last three minutes; the ring closes step by step.
18. **Midnight is a stacked hit.** At zero the numerals light, confetti drops and fireworks start together, then
    familiar music. (Same source.)
    → A held 1 → a tiny white star grows out of it → a blink of black → 24 rainbow beams on the kick → the ring bursts outwards → a spiral → HAPPY NEW YEAR → fireworks and 2027, inside 20 s.
19. **Seed the evening.** Sydney runs a 9 pm show and timed light segments before the midnight show.
    (Sydney NYE.) → Hours-to-go anchors, plus short "ring" stings on the hour that preview the motif.
20. **Fireworks grammar: opening, body, false finale, grand finale**, in single-colour sections with pauses, the
    biggest last. [Epic Fireworks](https://epicfireworks.com/blogs/news/the-ultimate-guide-to-at-home-firework-displays-part-fifteen-diy-choreography),
    [NRPA](https://nrpa.org/parks-recreation-magazine/2019/december/anatomy-of-a-great-fireworks-display) *(NRPA: snippet only)*
    → Shells, the beat-locked beams in colour, the wall show, a white finish, a false end card, then the real finale.
21. **Be on time.** People notice a countdown that is two seconds out (see `countdown-design.md`, principle 6).
    → Every hard cue is scheduled to *finish* sending on its beat; the engine refuses overlaps.
22. **Darkness just before zero.** *(Unsourced; universal practice.)* → 3 s of black before "10".

## E. The whole night

23. **Design a dynamic over the entire evening.** The warm-up must not peak; ride the peak briefly; come down.
    (Vice / Nitemind; [ZIPDJ](https://zipdj.com/blog/how-to-structure-a-dj-set) *(snippet)*.)
    → Phases: sundowner → into the wild → build → peak → the countdown → new year → deep night → sunrise.
24. **Colour follows mood**: warm for joy, blue and lavender for melancholy, red for fire. (ProSoundWeb.)
    → `sunset` at dusk and dawn, `jungle` early, `ice` for the build, `neon` at the peaks, `royal` (blue and violet) deep at night.
25. **Alternate what leads.** Anyma's designer lets the physical lead, "then flipping it". (Cool Hunting.)
    → Scenes alternate: beams lead, then a picture (logo, type, creature), then beams again.

## What we could not source

Nothing usable turned up on Swedish House Mafia, Burning Man, UVA, Rhizomatiks or Boiler Room specifically, and
the Eric Prydz articles could not be read (the "single-colour looks, long holds before the reveal" reputation of
EPIC/HOLO is hearsay here). London's and Dubai's final minutes are not documented in detail anywhere we found.
Kurt Hentschläger's *ZEE* (fog thick enough to erase the room, strobes) carries a photosensitive-epilepsy
warning: we borrow the dense-haze idea and leave the strobes out.
