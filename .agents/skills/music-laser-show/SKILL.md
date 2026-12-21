---
name: music-laser-show
description: Design and build a laser show synced to a song (or rework one) for the Light Elf projector in this repo - beat grid, sections, risers and drops, animated text, haze preview video and timing on the real laser. Use this whenever the user wants visuals "to music", a show for a particular track, a show that "flows with the music", reacts to a drop or the vocals, puts words or lyrics on the wall in time, copies the energy of a reference video (a reel, a festival clip), or says a show is boring, static or not synced; also when they hand over an MP3 or a video to learn from.
---

# Laser visuals to music

The goal is a show that feels *played*, not a slideshow: something moves on the wall every fraction of a second,
the big changes land on the music's downbeats, and each section of the song has its own identity. The hardware
can't receive a picture per beat, so the trick is to let the projector run the fast work itself (Program-mode
scene lists on its own clock) and to send a new list only every bar or two, timed so it lands on a downbeat.

Read `docs/FINDINGS.md` first if you haven't (hardware facts, Program channels), and the projector skill
`lightelf-laser` before sending anything. For picture-led scores, see `shows/run.py`. For full story shows, see
Fred again..'s Delilah (`shows/delilah.py`) and YAZ's Anymore (`shows/tracks/anymore.py`).

## Workflow

1. **Get the audio as a file** from the user (MP3/WAV/M4A) and keep it in `music/`, which is gitignored. Streaming
   services don't hand out audio or beat data, so a file is the only reliable source. Never commit a song.
2. **Fit the beat grid**: `.venv/bin/python -m tools.beatgrid music/song.mp3` (add `--bpm N` if its first guess
   is off by a lot). It fits the grid to the kick drum, which is more trustworthy than a generic beat tracker
   (on Delilah librosa said 136 BPM; the kicks said 133.996, which then matched every drop within 10 ms). It
   prints the first beat, tempo and per-bar bass/mids/highs. Find the downbeat (bar one) by ear-proxy: the bar
   where the bass energy jumps at a drop is a downbeat; count back in bars.
3. **Map the sections** from the per-bar energy table: intro, builds, risers, drops, breakdowns, outro. Write
   them as bar numbers. Bars are the unit for everything after this; seconds only appear via `bar(n, beat)`.
4. **Study a reference if the user gave one** (a reel, a clip): `.venv/bin/python -m tools.video_sync clip.mp4
   --sheet <scratch dir>` gives its motion per second, how many visible changes it makes per second, its strobe
   runs, its blackouts and where its changes sit within the beat, plus contact sheets to look at. Watch it in
   motion; stills hide the most important property (constant movement). See `references/reel-lessons.md` for
   what one strong reference taught us.
5. **Storyboard the pictures before writing cues.** Lay out the lyrics by section and index and, for each sung
   line, pick the word or short phrase that carries its meaning. Plan its picture, how that
   picture changes on each repeat, and the beams that sit between the lines. Map the song's story onto pictures
   across passes (in Run! the heart beats, then breaks, then becomes a skull on the line that asks if they're
   dead). It's far cheaper to fix a storyboard than a scored show. See `references/run-pictures.md` for how
   the first picture-led show was made. Aim high on design: a world with a recurring character, continuous-line figures,
   morphs, fake 3D camera moves and animation principles (`references/illustration-craft.md`). For a Delilah-style
   rewrite, read the Anymore case study in that reference before building the new score. Give each act a change
   in the character or situation that the viewer can see, and use the strongest musical returns to reveal those changes.
   **Read `references/famous-craft.md` before you storyboard**: it is how the best show so far was planned (the
   storyboard in the docstring, one energy arc with a motif that escalates, a rotator for a word that keeps coming
   back, a colour plan with the rainbow kept for one peak, ad-libs scored literally, and a `missed` list a test
   keeps empty).
6. **Write the show module** (`shows/tracks/<song_slug>.py`, found automatically by its file name: draft it as
   `shows/tracks/_draft_<song>.py` so a half-built file can't break other work). Keep scene-specific drawings with
   the score. Register a new picture with `icons.add(...)` when it is reusable by the library. Include constants for the grid,
   `bar(n, beat)`, the section list, then `cues()` returning the cue list. Keep text that belongs to the user
   (party name, logo) in `shows/settings_local.py`, never in the module.
7. **Render and measure**:
   - Render the video with the song as its soundtrack: `.venv/bin/python -u -m tools.render_video --song delilah`
     (add `--haze` to see beams in the air, as in a hazy room). A new song is found by the name it has in
     `shows/songs.py`.
   - Measure it with `.venv/bin/python -m tools.video_sync renders/<file>.mp4 --marks 0:intro,35.6:drop1,...`.
   - Read the per-section **lit** motion, the change per lit pixel. The renders are mostly black margin, so use
     the lit figure to compare them with a phone clip.
   - Targets from a strong reference: lit motion **20-30** and **3-9** visible changes per second in every
     active section; only deliberate blackouts and breaths go quiet.
   - Then extract frames around each drop, hook and picture moment and look at them. For a picture-led show
     also print the line-by-line picture table (`python -m shows.<song> --pictures`) and check each landing.
8. **Validate**: `.venv/bin/python -m unittest discover`, the song's tests (copy `tests/test_delilah.py`), then a
   fake-laser run `.venv/bin/python -m tools.music --simulate` (it plays the audio, so only when the user is
   there to hear it).
9. **Put the video in front of the user** (the review page artifact with timestamped notes works well when they
   are away) and iterate on their notes.
10. **On the real laser**, only when the user asks: `tools.music --send --address ...` from the Bluetooth-enabled
   Terminal tab. If they use Bluetooth speakers, measure the speaker lag once and pass `--audio-delay`.

### Variety across songs (the user's standing ask)
- **Your A-Knot, often and in many forms.** Use at least 4 different logo looks per song, spread across drops,
  builds and the outro, never the same one twice: `logo:knot`, `knot_gradient`, `knot_echo`, `knot_badge`,
  `knot_viewfinder`, `knot_pair`, `knot_halo`, `knot_hexagon`, `knot_diamond`, `knot_target`, `knot_rainbow`,
  `knot_roundel`, the `wall_*` frames, plus `brand.knot_partial(f)` for a mark drawing itself in. Mix it INTO the
  song's imagery too: the knot inside the motif's ring of rays, beside a word, as the drop's first hit.
  (Rainbow logo looks only where the song's rainbow is allowed.)
- **Built-in Program animations, large scale.** Use at least 2 `prog:*` looks per song (the projector's own
  animations: lightning, 3D cube, animals, dancers, a whale...): `library.LIBRARY["prog:animation_a:15"].cues(at, hold=...)`.
  They play smoothly at full size with no title card. Pick ones that fit the song's story, as a section's big moment. Give each one 2-4 bars. The preview renderer shows an animated built-in as a still webcam photo (the real
  projector animates it), so don't judge or cut it by video_sync: leave its time span out of the motion gate (pass those
  spans to video_sync --marks as sections named "builtin" and ignore those rows).
- **A wider range of line effects.** Don't lean on the same few beam lists. Draw on `geo:*` (lissajous, roses,
  spirographs, torus, moire, horizon grid, waves), `seq:*` (galaxy, kaleidoscope, tunnel_run, supernova, iris...),
  `haze:*` and `reel:*`. Use at least 8 different line looks per song, and pick ones no recent song leaned on
  (read the last two finished modules in shows/tracks/ to see what they used, and choose differently).
- **Haze moments, not only pictures on the wall.** In every song, build passages where the effect IS the beams
  in the haze: one long sweeping beam, sheets of light, fans that open and close, cones, tunnels, beams crossing
  the room (`haze:*` such as light_sheet_sweep, liquid_sky, fan_swing, scissor_planes, beam_sweep, laser_harp,
  searchlights, tunnel, double_helix; `reel:one_beam`, `reel:single_beam`, `reel:scissor`, `reel:lattice`). Few
  points, long straight lines and slow-to-medium sweeps read best in haze; detailed drawings turn to mush.
  Give at least one whole section (a build, a breakdown or an intro, 8+ bars) to haze-led beams with no picture,
  and in roughly one drop in three (decide per drop with the song's seed, `random.Random(seed).random() < 1/3`, so it's reproducible) put a haze sweep under or between the pictures; the other drops don't need one. Check it in the haze render (`--haze`), not just stills.
- **Songs not in English: go light on words.** Don't put many lyric words on the wall for a song that isn't
  sung in English (or for its non-English lines); tell its story with pictures, beams and the motif instead. Words
  are still welcome when they are simple and widely understood: a count ("uno, dos, tres"), a chant, the title,
  a name or one well-known word. Pictures still land on the sung lines.
- **Its own look.** Choose a palette, a font family and a signature effect family that set this song apart from
  the others already in shows/tracks/; say in the docstring what makes it different.
- **Words must read.** A word on the wall must be legible in the still frames: no doubled or out-of-register copy
  that breaks letters, no word squeezed under a picture, no one-colour-per-letter treatment in a serif font. If it
  doesn't read in the contact sheet, change it.
- **Literal imagery from the lyrics.** When a line names a concrete thing or action (a wave, swimming, a car,
  rain), draw that thing or action, not a generic symbol like a question mark.

## The kit: `shows/motion.py`

Build a new song on this kit rather than from scratch. `shows/delilah.py` scores a whole song with it.

- **Beat-locked lists.** `Grid(bpm, first_beat)` carries the tempo. `Grid.fit(patterns, beats)` spreads any
  number of steps over any number of beats, snapping each boundary to the true time (under 50 ms of drift
  inside a list). `Grid.riser(lit, beats)` is an accelerating on/off strobe (0.3 s down to 0.1 s) for builds.
  `Grid.budget(beats)` gives the largest frame that arrives in time.
- **22 beam patterns** that move on their own: `beam`, `twin`, `sweep`, `fan_scan`, `lattice`, `weave`,
  `curtain`, `tunnel`, `star_strobe`, `scissor`, `pinwheel`, `rails`, `gate_rush`, `star_chase`, `iris`,
  `ladder`, `orbit`, `cross_click`, `bloom`, `liquid`, `spiral`, `burst`. Each takes two colours and a
  variant `k`.
  - Wrap them in `busy(...)` (adds scanning, zoom or twist), `strobe(...)` (on/off at a third of a beat),
    `rainbow(...)`, `tint(...)` or `take_away(...)` (strip back before a drop).
  - Benchmarked one bar each, step-only patterns scored 8-18 lit motion; with motion channels added, 22-52.
- **Text** has three parts:
  - `lettering(text, font, scheme, ...)`: per-letter colour `SCHEMES` (ice, dusk, sunset, rainbow...), fonts
    from `lightelf/fonts`.
  - `STYLES`: 17 entrances: write, words, stack, coin, wave, roll, grow, tilt, chase, spin, tumble, zoom, beams,
    hit, echo, pulse, whisper.
  - `Looks`: rotates style, font and colour so no two text moments match.
- **Shape-preserving thinning.** `shape_fit`/`hard_fit` drop the points that matter least to each letter.
  Thinning evenly across a line turned every O into a V.
- **Lyrics.** `shows/lyrics.py` has `parse_lyrics` (reads a raw Genius copy; tolerates a torn first header;
  `tags={}` keeps the page's own section names), `Slot` and `assign` (gives the page's lines to a song's
  slots, section by section). Each song lists its own slots with measured positions:
  `python -m shows.run --slots --no-words` prints where each line lands without printing it.
- **Paced frames: blanked points are time.** A frame is drawn while it arrives, at 125 points a second, so
  blanked points inside it delay what follows. `motion.paced([(seconds, points), ...], dark=)` builds one
  frame whose parts each start on their own moment, and `Score.paced / sing / slam` place it: a count that
  slams in a number per syllable, a line that writes itself in from its vocal onset (karaoke), a drop frame
  that is dark first and whole on the downbeat when there is no room for a blackout cue. `shows/run.py` uses
  all three. **Checked on the projector (webcam, 2026-12-18): parts separated by waits do NOT arrive on cue.**
  While a frame is still arriving the projector loops everything received so far, the blanked waits included,
  so a part drawn before a long wait is only lit for a sliver of each loop and barely shows; the numbers of a
  paced count came out late, together, or not at all. One part with no wait (a word or line writing itself in
  as it arrives) and a dark lead before a single shape are fine. So anything that must be SEEN on its own
  moment (a count, a hit on a word) gets a frame of its own, ~0.48 s apart at least (0.13 s to send a small
  frame plus the 0.35 s gap), placed back from the last so each is early rather than late (`Score.count` in
  shows/run.py). And a short-lived frame must not use the size pulse (cnf 5): it gets caught mid-pulse, as a dot.
- **Pictures.** `shows/icons.py` (pictograms with steps and motions, `double_vision`) and `Score.picture` (a
  picture whole on its word): see "Pictures first, on the words".
- **Songs by name.** Register the module in `shows/songs.py`; then `tools.render_video --song <name>` and
  `tools.music --song <name>` find it.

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

In a song, `Score.look(bar, id, beats=..., colors=..., text=...)` places any library look on a bar, fitted to the
tempo.

## Lessons from the Delilah rebuild

- **A full line of text costs about 1.25 s to send**, and the projector draws it in as it arrives. So:
  - give anything that must be read, above all the artist credits, **two bars**, not one;
  - keep text frames to about 110 points where you can;
  - alternate long repeated lines with beam bars rather than writing them every bar (motion beats repetition).
- **Script and cursive fonts only survive on short words.** Long lines fall back to the plain font.
- **Look at the frames as well as the numbers.** The motion figures were fine while every O was a V.

## Lessons from the picture-led Delilah (v3)

- **A world and a lead character carry a whole song.** v3 follows one line figure through the song's story
  (trapped, pulled out on a rope, calmed, taken by the music, dancing free) with a palette per act; set pieces
  (cage orbit in fake 3D, rescue steps, heart → speaker → sun morph, beams that become touching hands, a tunnel
  fly-through, a dance-floor pull-back) live in `shows/illustrate.py` and the icons in `shows/icons.py`.
- **A small picture that only pulses is a hole in a drop** (lit motion 5-9 against 15-25 for beams). Frame it with
  light columns and turn it about its upright axis (cnf 8) so it reads as a figure on a turntable; cnf 7 flips about
  the horizontal axis and squashes figures flat. Expect some stills to catch the figure edge-on.
- **Storyboard from the cue points before rendering**: a sheet drawn straight from the frames takes seconds
  against minutes for a render, and catches garbled frames.
- **Budget the words first** and give the picture what is left; a frame thinned below its lettering floor is
  unreadable, and a rope can be five points. A multi-part paced frame pads its gaps with blanked points, so split
  it into two cues when it nears 160.
- **An aside less than a beat before a hook** goes in as the first part of the hook's frame, not its own cue.
- **Morph keyframes** need matched point counts only within one stroke role; spin or pump hides the rest.
- **The video event metric rewards strobing**, not picture changes: report cue counts beside it for vocal sections.

## Design rules that made the difference

These come from measuring a reference show frame by frame against its own audio, and from a show the user
called boring. The detail is in `references/reel-lessons.md`.

- **Never hold still.** Every look needs internal motion: rotation, scanning (h/v move), zoom-breathing, a
  draw-on, a colour chase, or an on/off flicker. A shape that sits unchanged for a bar is what "boring" means.
- **Change the configuration every 1-2 seconds** (every half bar to a bar in a drop), with a bigger change every
  4-8 bars. Repeats of a section should come back varied: same geometry in a new colour, mirrored, faster.
- **Build by addition, take away before the drop**: 1 beam, 2, 4, a fan, a lattice; then strip back (a V, an X)
  into darkness.
- **Risers are accelerating strobes**: on/off steps of a third of a beat, then a sixth, then faster, into a
  blackout of about **0.75 s**, then the densest look exactly on the downbeat.
- **Colour is an event**: mostly blue/cyan/white; colour creeps in as a tint, arrives as a one-bar burst, or
  punctuates a phrase end as a one-step gold flash. Save the full rainbow for the last drop.
- **Contrast needs real quiet**: a breakdown can be one breathing beam, but it still moves.
- **Pictures before words**: see "Pictures first, on the words" below.
- **Text is a performer, not a caption**: each time words appear, give them a different font, colour (or a
  colour fade across the letters), motion and entrance (letter by letter on the beat, drawing itself in, a word per
  beat zooming in, a coin flip, a scan sideways, built from beams, landing as the hit after a blackout).

## How to make it move on this hardware

- **Program scene lists do the fast work.**
  - A list has up to 20 steps of 0.1-25.5 s, and the projector loops it on its own clock.
  - Within one list you can strobe (alternate a look with a blank step), chase colours, switch geometry on
    every 8th, or accelerate (steps shrinking 0.3, 0.2, 0.1 s).
  - Each step's channels add continuous motion on top: rotate ≥128, zoom ≥128, h/v move ≥128, wave, draw ≥128,
    flow.
  - See the channel table in `docs/FINDINGS.md`.
- **Beat-lock the step lengths.**
  - Steps are tenths of a second, but beats aren't, so alternate lengths whose average is the beat. At 134 BPM
    that's 0.4 and 0.5 (`QUARTER`); for 8ths it's (0.2, 0.2, 0.2, 0.3).
  - `locked()` in `shows/choreo.py` builds these and corrects for a list starting on its second step.
    Its first step can linger if the previous step began recently, so keep slot one short (see `lightelf-laser`).
  - Drift is a few ms per bar, so resend or change lists at least every 8 bars.
- **Budget the sends.**
  - Cues need 0.3 s between them.
  - A 16-step list takes about 0.45 s to send. The mode switch adds about 0.19 s, and is skipped when a list
    directly follows another list (`show.chain`).
  - A drop cue therefore needs its blackout about 3 beats ahead, not 1. `lightelf.show.build` rejects
    overlaps, so let it tell you.
- **Drawn frames** (our own points, ≤160, about 100 to look solid) are for text, logos and custom shapes. They
  can carry firmware motion too, but each is a full send (about 1 s for a big frame), so put them on phrase
  boundaries.

## Pictures first, on the words

A show that is all text reads as slow (the user's words about the first cut of Run!: the verse was a line of text
a bar). Make shows **picture-led and lyric-synced**: every sung line gets the thing it names, drawn as a pictogram
that is whole on the wall as the word that names it starts; the text shrinks to the key word beside or after the
picture, or goes. Aim for pictures to outnumber text-only frames by a wide margin, in every section, drops included.

- **The kit is `shows/icons.py`**: about 30 single-stroke pictograms of 5-50 points (heart, skull, eye, eyes, dizzy
  face, spiral, hand, hands, counting fingers, tally, chequered flag, heartbeat trace, runner, stopwatch, room,
  person, people, stranger, question and exclamation marks, map pin, compass, lungs, wave, bolt, rocket, sparkles,
  scribble, arrow). `icons.icon(name, step, colors, size, x, y)` gives the points; `icons.ICONS[name]` has its
  number of steps, a firmware motion that suits it and a note on how it animates. `python -m shows.icons out.png`
  writes a contact sheet: look at it after adding or redrawing one.
- **Animate with steps and motion, never by streaming**: step 0 on a beat with its motion, the next step (the heart
  bigger, the skull's jaw dropped, the runner's other stride) a half bar later, the projector moving it in between.
- **`Score.picture(label, [(onset, points), ...], motion)`** lands each part whole on its word's onset (seconds), in
  one paced frame; `(onset, points, "write")` starts a part on the onset instead, for a run of words or a line that
  should draw itself across (the heartbeat trace, a wave: give it more points with `steps=4`). The cue's `lands`
  records what should be out when, so a test can hold every picture to within 0.1 s of its word.
- **What fits**: two frames a bar at most. A frame landing 2 beats after the last may have about 58 points at 135
  BPM, 2.5 beats about 86, 1.5 beats about 30 (`Score.room(at)` says). So: a cheap picture on the line's first word
  and a richer one (or picture plus key word) on its last; or one paced frame holding both when the second needs
  all the points (a word seen double). A Program list still needs three beats after any frame, so in a drop a
  bar of pictures is: frame on the downbeat, frame on the half bar, beams back on beat 1 of the next bar.
- **Choose the phrase before choosing the picture.** Prefer the action, emotional turn or hook. If a lone word
  loses its meaning out of context, use a short phrase or let the picture carry the line. Make a requested word
  or pairing a story beat, and reference the lyric by section and index in code. Then measure the selected word
  inside the line. An estimate within a quarter beat is often the limit in a dense mix.
- **Repeats come back different**: another picture, the next step of the same one, or the same in hotter colours.
  Let a picture tell the line's story across passes (the heart beats, then breaks, then pounds).
- **Seeing double** (`icons.double_vision`): any frame printed twice in two colours, out of register; a word needs
  about 1.8 times its own points (a sharp copy and a rougher ghost), so give it a whole bar's frame.
- Keep pictures tasteful and literal about what is safe to show: draw the feeling (a question mark, a dizzy face),
  not a substance.

## Words, lyrics and credits

Lyrics are the user's to supply. Don't fetch, transcribe or type out a song's lyrics yourself: that would be
reproducing copyrighted text. Ask the user to upload them as a text file (a raw copy from Genius is ideal),
alongside the MP3. Copy that file unchanged to `music/<song>-lyrics.txt`, which is gitignored. The show's parser
reads it at runtime:
- `[Section: singer]` headers anchor lines to the song's sections.
- `(ad-libs)` get a whisper style.
- Repeats of a line get a different style each time and build towards the next drop.
- Genius page clutter is skipped: the "… Lyrics" title, contributor counts, "Embed", "You might also like".

The words never go into code, tests, docs or tracked files. Refer to lines by section and index.
Without a lyrics file, use the song's **title** words plus words of our own (2027, the party name from settings).

**Credit the artists** in the outro before the final blackout (artist and featured vocalist), animated in the
show's style. The user sends these videos to the artists.

## Landing words on the vocal

Placing lyric slots from the song's structure ("the refrain starts at bar 35") put lines about a bar late, and a
pre-drop hook half a bar early. Measure the singing instead:

- Separate the harmonic part (`librosa.effects.hpss`), band-pass it to the voice (≈ 350-2500 Hz) and take its
  energy per half beat on the song's grid. A sung word is a step up from the bar before. This works well in sparse
  sections (intros, pre-drops, breakdowns); in dense drops synths fill the same band, so anchor on the first clear
  onset of a phrase and count bars from there, or ask the user for a note at the moment.
- A text frame should **finish arriving as the word starts**. Its send begins about its send time earlier
  (≈ 1 s for a full line), and it traces itself in meanwhile, which looks right: the word writes itself as it's
  sung. A second word group can sit on a quarter beat when the 0.3 s command gap needs the room.
- A synced lyric file often timestamps the **line**. For a featured word inside it, listen and check the next
  consonant or vowel in the local audio. Use repeated phrases to corroborate the offset. Test the chosen landing
  and inspect the finished lettering through the next cue's trace-in to check usable reading time.
- When the word must stay up into a drop, shorten the pre-drop blackout (0.36 s worked) rather than cutting the
  word early.
- Pin every fixed landing with a test, so later rework can't drift it.

## Lite shows: the playlist tier

A whole playlist cannot be scored by hand, so there are two tiers, named the way the user names them:

- **Lite** is the standard, and it means a show **scored by hand to the level of MPH's Run** (`shows/run.py`) and
  Famous (`shows/tracks/famous.py`): words synced to the singing, pictures on the lines, constant animation.
  `shows/lite.py` builds a show by rule; that automatic version is only the **starting point** (the analysis and
  a first pass) a song is raised from, never the finished lite show. "Lite" is not "less": every lite song gets the full analysis of its MP3
  (tempo, bars, sections, drops, risers, vocal onsets) and its lyrics, a picture and the word on most sung lines,
  patterns that change every bar or half bar in the drops, a riser and a blackout into every drop, the rainbow
  kept for the biggest one, credits at the end.
- **Story** ("full max story mode") is Fred again..'s Delilah (`shows/delilah.py`): a storyboard, a recurring
  character, pictures drawn for that song, every bar placed by hand. Promote a song to story only when the user
  asks or it plainly deserves one.

Every song in the user's NYE playlist gets at least a lite show; the user supplies each MP3 and lyrics file.

Per song (about 20 s of computer time, plus a look at the result):

1. Put the MP3 at `music/<slug>.mp3` and, if it has words, its Genius page at `music/<slug>-lyrics.txt`.
2. `.venv/bin/python -u -m tools.lite --new <slug>` (title, artists and Spotify id come from the playlist export in
   `music/playlist/*.json` if the slug is the track's title, else pass `--title/--artist`). It analyses the song
   (`tools/analyze_song.py`, cached in `music/analysis/<slug>.json`), builds the show, and checks it. `--all` does
   this for every MP3 in `music/` that has no show; `--list` says which songs have what.
3. **Look at `music/analysis/<slug>.png`** (energy per bar, sections, drops, vocal onsets) and at the report. The
   analysis is right about tempo, downbeat and drops for the songs with hand-fitted grids (within 0.001 BPM and
   5 ms), but check every new song by eye: a wrong downbeat shifts everything by a beat. Fix it in the song's
   entry in `shows/lite_songs.json`, never in code: `bpm` (when the tempo is read at a wrong relative), `shift`
   (beats to move the downbeat), `drops` (bars that are the drops, the last the biggest), `sung` (bar ranges where
   the lyrics are really sung, when a synth in the voice's band fools the onset finder), then `--force`.
4. `--render` writes the haze preview with the song (`renders/<slug>-haze.mp4`) and the cue list for the review
   page (`renders/review/<slug>.json`). Watch it; measure it with `tools.video_sync` like any show.
5. Tune with the other entry fields, not code: `palette` (ice, ember, jungle, violet, gold), `seed` (another roll
   of the same rules), `credits` (how the artists read on the wall, each up two bars), `keywords` (words to
   prefer from a line), `pictures` (`{word: icon name}` for this song's own imagery).

How a lite show is put together (`Composer.build`, in this order, each layer only where the last left room):
credits and the final dark; for each drop a riser (`fx:riser`, accelerating), 0.75 s of dark and the densest
frame on the downbeat (a rainbow one for the biggest); the sung lines, read from the lyrics page at runtime: each
line's key word gets **its pictogram on the vocal onset and the word half a bar later** in rotating fonts,
colours and entrances (`KEYWORD_ICONS` maps ~350 words to the library's `icon:` looks, `HINT_ICONS` catches
everyday words; a repeated line shows its next word and the picture's next step; a counted line is fingers);
lines under a `[Drop]`/`[Chorus]` header and a word sung into the drop land inside the drop; the mark and the
party name once each in a calm part; then the fill: calm beam and geometry looks every two bars in intros and
breaks, a climb through the builds, and in drops an 8-bar phrase of beam patterns (busy and strobe wrappers,
halves, a picture bar that brings the song's own pictures back, a word moment), all picked by `library.find` with
the seed and never the look just used. Without a lyrics page the title's words and party pictures take the
word moments.

Rules it enforces (`lite.validate`, and `tests/test_lite.py` on made-up songs): sends in time, 160 points, rainbow
only in the biggest drop, dark before every drop, no look twice running, no drop still for over two bars,
credits readable, ends dark; and two things learned on the wall: **no parts timed by waits inside one frame** (a
counted number or a hit gets its own cue, 0.48 s apart at least) and **no size pulse on a frame replaced within a
bar and a half** (it is swapped for a gentle warp).

Grow it where every song gains: a word with no picture goes in `KEYWORD_ICONS` (or a new pictogram in
`shows/icons.py` + the library), a look that reads badly leaves its pool (`lite.pool`). Lyric words never go in
code, labels or reports: the report names lines by section and number (`--words` prints them to your terminal).

## Reviewing with the user

Render the show with its song (and `--haze` if the room has haze) and put it on the review page; the
`laser-show-preview` skill covers rendering, the page, reading their timestamped notes and diagnosing "the video is
out of sync" reports.

## Before calling it done

- [ ] Per-section lit motion and changes per second measured, and in the reference's range.
- [ ] Every drop has deliberate contrast before the hit, with first visible light within a frame of the measured
      musical attack. Check which sound earns the main hit when a pickup and the full drums arrive separately.
- [ ] Check rendered frames by eye around each drop and text moment. Read the completed word and check how long it
      stays unobstructed between the incoming draw and the next cue's trace.
- [ ] Every sung line has a picture landing within 0.1 s of its word (a test holds it), and pictures outnumber
      text-only frames in every section.
- [ ] Tests pass; the show builds with no overlap; a fake-laser run lands every cue.
- [ ] Nothing private or copyrighted is in a tracked file (song, lyrics, party name, logos, Bluetooth address).
