---
name: laser-show-design
description: Design or rework a timed laser show that isn't scored to one song - a New Year countdown and celebration, an all-night set list, a party's recurring logo/name/message moments, haze beam looks, or wayfinding signs - for the Light Elf projector in this repo. Use whenever the user asks for a countdown, a set list for a whole night, "more animations", logo or party-name looks, haze effects, a hype moment ("ARE YOU READY"), a credits or sign-off card, signage pointing guests somewhere, or says a show feels random, like a slideshow, tacky or flat. For a show synced to a specific track use music-laser-show instead; for sending to the hardware see lightelf-laser.
---

# Designing a timed laser show

A good show here is **authored**: it has acts, a reveal it builds towards, motifs that come back changed, and
darkness used on purpose. The failure mode is a slideshow, i.e. one nice look after another with no arc. The user
of this repo said exactly this about the first draft and loved the version with a false finale and a build.

Read `docs/show-craft.md` (principles, each with its source and where it lives in the code) before designing, and
`docs/countdown-design.md` / `docs/night-design.md` for how the existing countdown and night are built. The
hardware rules are in the `lightelf-laser` skill: one command per look, motion comes from the projector.

## What makes it good (the short version)

- **Plot it like a play.** Acts with their own palette and one or two shapes each. Design the one big reveal first
  (here: a ring that closes for ten minutes, darkness, then bursts at zero) and build everything towards it.
- **Darkness is a material.** Blackouts mid-piece, 3 s of black before "10", half a second before the hit. A drawn
  frame traces itself in as it arrives, so every return from black is a free reveal.
- **Abstraction, then numbers, then words.** Geometry early; the clock and digits in the final minutes; words at
  the climax.
- **Save something.** Tag the strongest looks (full rainbow, fireworks, the year wave) as reserved so they appear
  only after the moment they belong to. Before midnight keep to blue, cyan, white and violet.
- **Motif and reprise.** A logo, a ring, a horizon line: introduce early, bring back transformed.
- **Fireworks grammar:** opening, body, false finale, grand finale. A fake ending followed by darkness and a
  surprise is the strongest beat we have found.
- **Ask what the user likes and keep a note of it.** Taste beats theory: in this project the owner disliked
  anything Christmas and static, simple line illustrations ("tacky"), and liked motion-rich logo looks and a
  multi-colour year wave. Static pictures should at least move (draw on, sink, rise, flip).

## Pictures and animation, not slideshows of words

The same lesson as the music shows: words are expensive to send and read as slow, pictures are cheap and land
fast. Messages, signs, hype and sign-offs work best as a picture plus a key word (a runner and "RUN", a heart
that cracks, a map pin and "BY THE DOOR"), animated by sending its next step a beat or two later while the
projector's own motion (pulse, warp, spin) moves it in between. Use the pictogram kit `shows/icons.py` and the
other reusable looks rather than drawing one-offs; a look made for one song or moment should be available to
the whole night. `music-laser-show` → "Pictures first, on the words" has the mechanics and its
`references/run-pictures.md` the worked example.

## The shared look library (`shows/library.py`)

Every reusable look (pictograms, beam patterns, text entrances, haze looks, geometry, reel looks, Program
sequences, logo/name looks, safari pieces, countdown pieces, whole scenes) is registered once with a stable id
(`icon:heart`, `beam:lattice`, `text:coin`, `haze:liquid_sky`, `seq:lighthouse`, `logo:knot_halo`), an energy
1-5 and tags, and builds the same way: `library.get(id).cues(at, colors=..., text=...)`. Find and pick with
`library.find(kind=..., tags=..., energy=...)` and the seeded `library.pick(seed, ..., avoid=recent)`.

- **Reach for the library first**, and add to it rather than writing a one-off: a look made for one song or one
  moment of the night is then there for every show. Register new looks in `shows/library.py` and refresh the id
  snapshot (`python -m tools.library ids --write`); a test fails if a look in the source modules isn't registered.
- **Browse it**: `python -m tools.library list --kind icon --tag party`, `python -m tools.library show icon:heart`,
  or the gallery page (`docs/library.html`, on the Pages site) with stills, animations, filters and search.
  `docs/LIBRARY.md` has the guide and the generated catalogue.
- After adding looks, regenerate the public gallery with `python -m tools.library gallery`: it renders from a clean
  checkout so nothing private can leak (see `publish-laser-repo`), then check the contact sheets by eye.

The all-night set already draws its fill from it (`shows/night.py`: haze/geometry/sequence looks by energy and
tags, plus short icon, beam and reel "stings" between them; `STINGS = False` turns those off).

## Hype, credits and sign-off moments

- A hype line ("ARE YOU READY") works in the last minutes before the count: short words, big, one per beat, with
  darkness either side.
- Credits and sign-offs ("brought to you by", "HAPPY NEW YEAR FROM …") need to be readable: two short lines, one
  colour each, held long enough (≥ 2 s after the frame finishes arriving). Use the real logo when the user can
  supply it as an SVG (kept private, see `publish-laser-repo`); trace it with the SVG loader rather than
  imitating a brand's typeface.
- Drop the jokey or cringe line if the user pushes back; keep the simplest wording they approve.

## Haze

In haze the beams in the air are the show, not the picture on the wall.

- Few points, bright: fans, single lines (sheets you stand under, "liquid sky"), cones (circles become tunnels),
  harps, lighthouses. 6-40 points per frame. Detailed drawings turn to mush.
- Slow movement reads better than fast: one sweep over many seconds.
- Graphics and aerials are different modes: cut between them, don't mix.
- Aim above head height. Keep dot beams moving. No full-frame hard strobe (photosensitivity).
- Preview them with the haze renderer (`laser-show-preview` skill) before anyone has a haze machine running.

## The countdown: engineering it to be on time

People notice a countdown that's two seconds out, so timing is designed backwards from deadlines:

- Each cue states when it must **land**; its send starts `land - send_seconds`. `lightelf.show.build` computes this
  and rejects overlaps (0.3 s command gap included). Let it tell you; don't paper over an overlap.
- Keep the busiest stretch cheap: digits ≤ 40-45 points so each lands in under half a second; the zero hit is a
  tiny frame (a few diameters) that's on the wall 0.13 s after its first byte.
- Midnight is a fixed constant, never "the nearest midnight". Practise with `--rehearse SECONDS` (midnight = now +
  N) and `--from/--until` to rehearse just the last 15 s.
- `--simulate` runs against a fake laser in real or scaled time; run it after every change.

## The all-night set (`shows/night.py`, `lightelf/live.py`)

- **Hard cues** (the countdown block, hourly anchors) are built up front and immutable. **Soft cues** fill the
  gaps and are generated lazily; a soft cue may start only if it finishes before the next hard cue's send start,
  otherwise it's dropped, never late.
- Fill with **scenes** (3-6 cue mini-sequences with their own arc), not single random picks. Energy moves in waves
  inside each phase (build, crest, a "moment", calm) with a forced breather after a few high cues.
- Something should happen every ~15 minutes: an hour marker, a logo sting, a set piece at :30.
- Live operator keys: `n` next, `h` hold, `b` go big, `m TEXT` message, `p` pause for speeches, `r` resume, `!` panic
  off. Inside the countdown lock window only `!` and `r` work.
- The Mac's monotonic clock stops during sleep: run under `caffeinate`, on mains power, resync the wall clock, check
  NTP before midnight.

## Built-in effects without title cards

Changing built-in effect *family* (line, animation, christmas, outdoor) shows a title card that can't be hidden.
Plan the night so built-ins stay in one family (prime it before guests arrive) and get other graphics through
Program mode, which never shows a card. Never schedule the Christmas family if the user doesn't want "Merry
Christmas" on the wall.

## Signs that point guests somewhere

- Say the place in words ("by the decks", "by the front door") and keep the location text in
  `shows/settings_local.py` so it can change without code and never goes public.
- Arrows must point the right way **as guests see the wall**; verify on the webcam, because mirrored scrolls and
  flips are easy to get backwards.
- Make different kinds of sign look different (motif and colour) when they point the same way.
- Keep signs occasional, away from the countdown, and drop any the user finds confusing (route maps, cryptic
  codes, countdown-to-closing nags).

## Before calling it done

- [ ] The arc is written down (acts, the reveal, where darkness falls) before the cues.
- [ ] `tools.countdown` / `tools.night` dry runs build with no overlaps; `--simulate` lands every hard cue.
- [ ] Contact sheets checked by eye; no illegible text, no off-taste content.
- [ ] A preview video is in front of the user (see `laser-show-preview`), and their notes are addressed.
- [ ] Anything private (party name, logos, locations) lives in `settings_local.py`.
