# The look library

Every reusable laser look in the repo is in one registry, `shows/library.py`, so a new song, the countdown and the
all-night set all draw from the same kit, and a look made for one show is there for the next.

- **Browse it with pictures:** the [gallery](https://amirldn.github.io/lightelf-td5322a-ble-laser-projector/library.html)
  (`docs/library.html`): filter by kind, tag and energy, search, click a look for how to use it.
- **Browse it in a terminal:** `.venv/bin/python -m tools.library list --kind icon --tag party`, and
  `.venv/bin/python -m tools.library show icon:heart`.
- **The catalogue** at the bottom of this page is generated from the registry.

The library does not replace the modules the looks were written in (`shows/icons.py`, `motion.py`, `beams.py`,
`geometry.py`, `reel.py`, `choreo.py`, `brand.py`, `safari.py`, `nye_countdown.py`, `scenes.py`). It wraps them:
each look gets a stable id, an energy, tags, and one way to build it.

## Using a look

```python
from shows import library

heart = library.get("icon:heart")
heart.cues(at=12.0, colors=("red", "white"))      # show cues: frames or Program lists, timed from 12.0 s
heart.steps()                                     # the same as Steps (label, points, motion, hold, scenes)
heart.energy, heart.tags, heart.points, heart.animates

library.find(kind="beam", tags={"haze"}, energy=(3, 5))                 # every match, in registry order
library.pick(2027, kind=("haze", "geo"), tags={"calm"}, avoid=recent)   # one, by seed: same seed, same look
```

In a song, `motion.Score.look` places a look on a bar, fitted to the song's tempo:

```python
s = motion.Score(motion.Grid(BPM), bar)                      # as in shows/delilah.py and shows/run.py
s.look(16, "beam:lattice", colors=("blue", "white"), k=1)    # one bar of the lattice, landing on bar 16
s.look(17, "fx:strobe", on="beam:cross_click", beats=2)      # a wrapper applied to another look
s.look(20, "icon:heart", beats=4, colors=("red", "white"))   # two steps of the heart, half a bar each
s.look(24, "text:coin", beats=8, text=line)                  # words, with the "coin" entrance
```

In the all-night set (`shows/night.py`) the soft fill is drawn from the library:

```python
for kind in FILL_KINDS:                                      # ("seq", "haze", "geo"): full-length looks
    for entry in library.find(kind=kind): ...
library.find(kind=("icon", "beam", "reel"), tags={"sting"}, exclude={"strobe"})   # the short "stings"
cue = library.get(item.id).cues(0, hold=hold)[0]             # the cue the night sends
```

### A whole show from the library: lite music shows

`shows/lite.py` builds a complete music show from nothing but library looks and a measured analysis of the song:
`library.find` by kind, tag and energy for each section (calm looks in intros and breaks, beam patterns and the
`fx:` wrappers in drops, `text:` entrances for the words, `icon:` pictograms for the words that have one, `logo:`
looks now and then, credits at the end). One command per song:

```
.venv/bin/python -u -m tools.lite --new my-song --render     # music/my-song.mp3 -> analysis -> show -> checks -> preview
.venv/bin/python -u -m tools.lite --all                      # every song in music/ that has no show yet
```

The song's few settings live in `shows/lite_songs.json`; the song, its lyrics and its analysis stay in the
gitignored `music/`. A look you add to the library with the right kind, energy and tags is picked up by every
lite show. The full workflow is in `.claude/skills/music-laser-show/SKILL.md` ("Lite shows: the playlist tier").

## What every look accepts

Anything a look has no use for is ignored, so the same call works on all of them.

| Argument | Meaning |
|---|---|
| `grid` | A `motion.Grid` (the tempo). Beat-locked kinds (`beam`, `icon`, `text`, `fx`) fit themselves to it. Default: 120 BPM. |
| `beats` | How long the look has, in beats of the grid. |
| `colors` | Colour names. Drawn frames are recoloured in order of appearance. Program lists take the first two as main and accent (`white red purple blue green yellow cyan magenta own cycle`). Text takes a `motion.SCHEMES` name (`"ice"`, `"sunset"`…) or a tuple. Icons take `(main, accent)`. |
| `text` | The words, for looks tagged `needs-text`. Each has a neutral sample of its own. |
| `k` | A variation number: the same look, not the same again. |
| `palette` | A `brand.PALETTES` name (`ice`, `sunset`, `neon`…), for logo looks and scenes. |
| `hold` | (`cues` only) Seconds for the whole look. Its steps keep their proportions. |
| others | Kind-specific: an icon's `size`, `x`, `y`, `mirror`; a beam's `wrap="busy" \| "strobe" \| "rainbow"`; an fx's `on="<id>"`; a text's `font`. |

`cues()` always returns a list `lightelf.show.build` accepts: frames of at most 160 points inside ±340, and no
cue that would still be sending when the next must start. In a scene, a step that can't be sent inside the hold
before it lands as soon as it can. Beat-locked looks are never moved off the beat: if one doesn't fit the tempo,
`show.build` says so.

## Kinds

| Prefix | What | Where it lives |
|---|---|---|
| `icon:` | Pictograms with steps and a firmware motion | `shows/icons.py` |
| `beam:` | Beam patterns: Program lists fitted to the tempo | `shows/motion.py` (`PATTERNS`, `take_away`) |
| `text:` | Text entrances: the same words, a different arrival | `shows/motion.py` (`STYLES`, spell) |
| `fx:` | Wrappers that change another look: double vision, gradient, busy, strobe, rainbow, riser | `shows/icons.py`, `brand.py`, `motion.py` |
| `haze:` | Drawn haze looks: sheets, fans, cones | `shows/beams.py` (`LOOKS`) |
| `geo:` | Drawn geometry | `shows/geometry.py` (`LOOKS`) |
| `reel:` | The beam-show vocabulary on a 120 BPM pulse, and its drawn beam frames | `shows/reel.py` |
| `seq:` | Keyframed Program sequences the projector loops by itself | `shows/choreo.py` |
| `logo:` | The mark, the wordmark, the party name, the wall show | `shows/brand.py`, `shows/reel.py` |
| `safari:` | Eyes, birds, tracks, sun, grass, rain, fireflies | `shows/safari.py` |
| `nye:` | The countdown's graphics: clock, digit, fireworks, the year | `shows/nye_countdown.py` |
| `scene:` | Authored multi-step pieces with their own arc (what the night plays) | `shows/scenes.py` |
| `prog:` | Curated single Program-mode graphics | `shows/program_picks.json` |

Colour schemes for text (`motion.SCHEMES`), gradient palettes (`brand.PALETTES`) and fonts (`motion.FONTS`) are
arguments, not entries.

## Tags

- **From where the look was written:** `calm`, `peak`, `haze` (reads well as beams in the air), `beam`,
  `geometry`, `festive`, `reserved` (the countdown's own: held back until after midnight), `safari`, `animal`,
  `brand`, `knot`, `type`, `party`, `time`, `dark`…
- **Worked out by the registry:** `frame` or `program`; `multi-step`; `beat-locked`; `needs-text`; `colour-able`;
  the motion (`still`, `spin`, `coin`, `flip`, `tumble`, `zoom`, `pulse`, `grow`, `scroll`, `warp`, `draw-on`,
  `step`, `strobe`, `scan`, `colour-chase`); and `vendor` (it uses the projector's own figurative graphics).
- **`sting`:** short looks the night drops between its scenes: party-safe pictograms, beam patterns and reel
  sequences. The night leaves out anything tagged `strobe`.

## Adding a look

1. Write it where its kind lives (a new pictogram in `shows/icons.py`, a new pattern in `motion.PATTERNS`…).
   Most kinds are picked up from their module's own table. Icons, beam patterns and text styles also need a line
   in `ICON_FACTS`, `BEAM_FACTS` or `TEXT_FACTS` in `shows/library.py` (energy and tags); the tests fail until
   they have one.
2. `.venv/bin/python -m tools.library show <id>` and look at it.
3. `.venv/bin/python -m tools.library ids --write` adds the id to `tests/library_ids.txt`. Ids are a promise:
   shows refer to looks by id, so the tests fail if one disappears or is renamed.
4. `.venv/bin/python -m tools.library gallery`, then `tools.library sheets` and look at the sheets.

## The cherry family (`shows/cherry.py`)

Red fruit on green stalks, and the A-Knot they hang from. Nothing in it is a still picture, and every look keeps
its own colours whatever palette a show asks for. Find them with `library.find(tags={"cherry"})`. They sit under
the kinds the all-night set already draws from, so the night plays them with no change to `shows/night.py`:

| Id | Energy | What it is |
|---|---|---|
| `geo:cherry_twirl` | 1 | a pair hung by its stalks, twirling slowly (coin turn) |
| `geo:cherry_blossom` | 1 | a branch in flower with the first fruit, petals falling, a breeze through it |
| `geo:cherry_bough` | 2 | a bough of cherries at three lengths, wind in the orchard |
| `haze:cherry_stalks` | 2 | for haze: two green stalks as sheets of light, a red cone hanging on each |
| `geo:cherry_tied` | 2 | the pair hanging from the A-Knot, the knot their stalks are tied in |
| `geo:cherry_orbit` | 3 | three cherries orbiting the A-Knot |
| `geo:cherry_wheel` | 4 | six cherries on a pinwheel of stalks, turning |
| `geo:cherry_reels` | 4 | slot-machine reels rolling upwards and round |
| `haze:cherry_burst` | 5 | the cherry bomb going off: red and green beams out of a point, again and again |
| `reel:cherry_grow` | 2 | sting, 16 s: a bud flowers, sets green fruit, ripens |
| `reel:cherry_drop` | 3 | sting, 16 s: a cherry drops, bounces up cracked, comes back as a heart |
| `reel:cherry_tie` | 3 | sting, 16 s: loose stalks tie themselves, stroke by stroke, into the A-Knot |
| `beam:cherry_jackpot` | 4 | sting, 8 s: the reels roll, stop on cherry cherry cherry, and pay out |
| `reel:cherry_bomb` | 5 | sting, 16 s: the stalk is a fuse; it fizzes down, a dark beat, the burst |
| `icon:cherry`, `icon:cherry_heart` | 2 | pictograms for song shows (and stings): a pair swinging; a cherry that drops and comes back a heart |
| `scene:cherry_orchard`, `scene:cherry_knot`, `scene:cherry_bomb` | 2, 3, 5 | longer pieces built from the above (`cherry.SET_PIECES`) |

The one-frame looks (`cherry.LOOKS`) are what the night holds for a minute; the arcs (`cherry.ARCS`) are tagged
`sting` and played whole. All carry `festive`, so the night keeps them out of the 23:00 run-in to the countdown
and the lite song shows (which recolour what they pick) leave them alone. The scenes are in the library but not
in `shows/scenes.py`'s table, so the night does not schedule them as scenes yet.

## The gallery, and keeping it public-safe

`tools.library gallery` renders a still PNG and a short animated WebP of every look into `docs/library/`, and
writes `docs/library.html` and the catalogue below.

- It never renders from your working folder. It makes a clean `git worktree` of `HEAD`, copies in only the
  changes git would let you commit (nothing gitignored: no `settings_local.py`, logos, songs or lyrics), renders
  there and copies the result back. So logo looks show the placeholder knot and "NYE PARTY".
- The renderer refuses to make a public gallery anywhere it can see personal settings, logo artwork or `music/`.
- Text looks use neutral sample words (`LASER`, `HELLO`, `2027`), never lyrics.
- Looks that are just the projector's own figurative graphics (the animals, the curated `prog:` picks) get no
  picture: that artwork is the vendor's. Steps like that inside a scene are skipped in its preview. Looks built
  from the plain shapes (lines, rings, stars) are drawn from the projector's point table, which is used to
  render but is not in the repo.
- `tools.library gallery --private` renders with your own logo and name into `previews/library/` (gitignored).
  Never publish that one.

The pictures are the show renderer's simulation (`tools/render_video.py`; beams are shown in haze). Motion
speeds are educated guesses until filmed on the laser.

## Catalogue

<!-- catalogue:start (generated by tools.library gallery: do not edit by hand) -->

406 looks. `—` under points means the look is all Program lists (the projector's own graphics, stepped and moved by the projector); under preview, that the public gallery shows no picture of it.

### Pictograms (`icon:`, 53)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`icon:heart`](library/icon-heart.webp) | 3 | 26 | 4 | pulse | beat-locked, colour-able, love, party, picture, sting | beats (small, big, on a zoom pulse), then cracks, then falls in two |
| [`icon:skull`](library/icon-skull.webp) | 3 | 40 | 2 | pulse, warp | beat-locked, colour-able, dark, picture | its jaw drops and shuts; it breathes |
| [`icon:eye`](library/icon-eye.webp) | 2 | 19 | 4 | pulse, warp | beat-locked, colour-able, dark, picture | looks about and narrows; swims on a warp (blurred) |
| [`icon:eyes`](library/icon-eyes.webp) | 2 | 34 | 4 | pulse, warp | beat-locked, colour-able, dark, picture | a pair looking left and right; warped |
| [`icon:dizzy`](library/icon-dizzy.webp) | 4 | 34 | 4 | spin | beat-locked, colour-able, picture, playful | the head tips, the coil eyes turn, the whole face spins |
| [`icon:spiral`](library/icon-spiral.webp) | 4 | 27 | 4 | pulse, spin | beat-locked, colour-able, geometry, party, picture, sting | spins fast and pumps |
| [`icon:hand`](library/icon-hand.webp) | 4 | 24 | 3 | warp | beat-locked, colour-able, party, people, picture, sting | thrown side to side with shake marks; shaken by a hard warp |
| [`icon:hands`](library/icon-hands.webp) | 4 | 39 | 2 | warp | beat-locked, colour-able, party, people, picture, sting | two hands tipping in and out; a hard warp |
| [`icon:fingers`](library/icon-fingers.webp) | 3 | 18 | 4 | pulse | beat-locked, colour-able, count, picture | one more finger up on each step: a count |
| [`icon:tally`](library/icon-tally.webp) | 3 | 10 | 5 | pulse | beat-locked, colour-able, count, picture | one more stroke on each step, the fifth struck through |
| [`icon:flag`](library/icon-flag.webp) | 3 | 25 | 2 | warp | beat-locked, colour-able, picture, race | the chequered cloth ripples one way then the other; waves on a warp |
| [`icon:ecg`](library/icon-ecg.webp) | 3 | 16 | 3 | pulse | beat-locked, colour-able, love, picture | traces itself across as it arrives; one beat, two beats, the flat line |
| [`icon:runner`](library/icon-runner.webp) | 4 | 20 | 2 | pulse, warp | beat-locked, colour-able, people, picture, race | two strides that alternate; step it across the wall |
| [`icon:stopwatch`](library/icon-stopwatch.webp) | 3 | 21 | 4 | pulse | beat-locked, colour-able, party, picture, race, sting, time | the hand jumps a quarter round on each step |
| [`icon:room`](library/icon-room.webp) | 2 | 18 | 4 | shrink | beat-locked, colour-able, dark, picture | closes in a step at a time; shrinks on a loop |
| [`icon:person`](library/icon-person.webp) | 2 | 15 | 3 | pulse | beat-locked, colour-able, party, people, picture, sting | arms down, waving, both up |
| [`icon:people`](library/icon-people.webp) | 3 | 45 | 3 | pulse, warp | beat-locked, colour-able, party, people, picture, sting | three friends taking turns to wave |
| [`icon:stranger`](library/icon-stranger.webp) | 2 | 48 | 3 | pulse, warp | beat-locked, colour-able, dark, people, picture | a figure with a question mark for a head: one, nearer, then three |
| [`icon:question`](library/icon-question.webp) | 3 | 14 | 4 | coin | beat-locked, colour-able, picture, playful | tips one way and the other; turns like a coin |
| [`icon:exclaim`](library/icon-exclaim.webp) | 4 | 9 | 2 | grow | beat-locked, colour-able, picture, playful | punches out of a point, bigger on the second step |
| [`icon:pin`](library/icon-pin.webp) | 2 | 25 | 2 | pulse | beat-locked, colour-able, picture, place | a map pin that lifts off its spot and drops back |
| [`icon:compass`](library/icon-compass.webp) | 3 | 27 | 4 | spin | beat-locked, colour-able, picture, place | the needle swings on each step and the whole thing turns: lost |
| [`icon:lungs`](library/icon-lungs.webp) | 1 | 19 | 2 | pulse | beat-locked, calm, colour-able, picture | breathe out, breathe in; a slow pulse |
| [`icon:wave`](library/icon-wave.webp) | 2 | 34 | 4 | pulse, warp | beat-locked, calm, colour-able, picture | two lines of swell rolling on a quarter wave a step; rides a warp |
| [`icon:bolt`](library/icon-bolt.webp) | 5 | 7 | 2 | tumble | beat-locked, colour-able, party, peak, picture, sting | flickers mirrored; tumbles on both axes |
| [`icon:rocket`](library/icon-rocket.webp) | 5 | 23 | 2 | tumble, warp | beat-locked, colour-able, festive, party, peak, picture, sting | the flame flares; it tumbles end over end |
| [`icon:sparkle`](library/icon-sparkle.webp) | 3 | 9 | 2 | pulse, spin | beat-locked, colour-able, festive, party, picture, sting | twinkles big and small, turning |
| [`icon:sparkles`](library/icon-sparkles.webp) | 3 | 27 | 2 | pulse, warp | beat-locked, colour-able, festive, party, picture, sting | three sparkles swapping sizes |
| [`icon:scribble`](library/icon-scribble.webp) | 4 | 27 | 3 | tumble | beat-locked, colour-able, picture, playful | a new tangle on each step, tumbling |
| [`icon:arrow`](library/icon-arrow.webp) | 3 | 5 | 2 | grow | beat-locked, colour-able, picture, place | jumps forward; punches out of a point |
| [`icon:slump`](library/icon-slump.webp) | 1 | 20 | 2 | pulse, warp | beat-locked, colour-able, dark, people, picture, story | curled up on the floor; the head lifts; it breathes |
| [`icon:trapped`](library/icon-trapped.webp) | 2 | 25 | 3 | shrink | beat-locked, colour-able, dark, people, picture, story | the box steps in round the curled-up figure; shrinks on a loop |
| [`icon:cage`](library/icon-cage.webp) | 2 | 36 | 4 | pulse, warp | 3d, beat-locked, colour-able, dark, people, picture, story | a camera orbits the figure in its cage: a new angle each step |
| [`icon:rope`](library/icon-rope.webp) | 2 | 13 | 3 | warp | beat-locked, colour-able, picture, story | let down a step at a time, swaying less each step |
| [`icon:rescue`](library/icon-rescue.webp) | 4 | 30 | 4 | pulse | beat-locked, colour-able, people, picture, story | the figure rises out of the hole on the rope, a step higher each time |
| [`icon:unravel`](library/icon-unravel.webp) | 3 | 27 | 5 | pulse, spin | beat-locked, colour-able, morph, picture, story | a tangle morphs into a rope, the rope into a hand reaching down; a spin hides the swaps |
| [`icon:touch`](library/icon-touch.webp) | 2 | 31 | 4 | pulse, warp | beat-locked, colour-able, love, people, picture, story | two beams become two hands that reach and meet, with a spark |
| [`icon:bubble`](library/icon-bubble.webp) | 2 | 30 | 3 | pulse, warp | beat-locked, colour-able, people, picture, playful | a speech bubble, then one that answers, then the answer grows |
| [`icon:speaker`](library/icon-speaker.webp) | 4 | 19 | 4 | zoom | beat-locked, colour-able, music, party, picture, sting | throws one more ring of sound each step; pumps hard |
| [`icon:metronome`](library/icon-metronome.webp) | 4 | 12 | 4 | warp, zoom | beat-locked, colour-able, music, picture, time | the arm swings wider each step; pumps |
| [`icon:note`](library/icon-note.webp) | 3 | 17 | 2 | pulse, warp | beat-locked, colour-able, music, party, picture, sting | two notes, then one, tipping from side to side on a warp |
| [`icon:dancer`](library/icon-dancer.webp) | 5 | 23 | 4 | zoom | beat-locked, colour-able, music, party, peak, people, picture, sting | an arm up each side, a crouch, then the jump; pumps on the beat |
| [`icon:couple`](library/icon-couple.webp) | 4 | 38 | 2 | coin | beat-locked, colour-able, love, party, people, picture, sting | hand in hand, then a twirl; turns like a coin |
| [`icon:laugh`](library/icon-laugh.webp) | 4 | 25 | 2 | warp, zoom | beat-locked, colour-able, party, picture, playful, sting | the head goes back and the mouth wider; shakes |
| [`icon:calm`](library/icon-calm.webp) | 1 | 17 | 4 | pulse, warp | beat-locked, calm, colour-able, morph, picture | a jagged line settles into a swell and then almost flat, a step at a time |
| [`icon:sun`](library/icon-sun.webp) | 3 | 27 | 2 | pulse, spin | beat-locked, colour-able, festive, party, picture, sting | the rays turn and lengthen; it spins slowly and breathes |
| [`icon:birds`](library/icon-birds.webp) | 2 | 15 | 2 | pulse, warp | beat-locked, calm, colour-able, festive, picture | three birds, wings up then down |
| [`icon:shock`](library/icon-shock.webp) | 5 | 30 | 2 | grow | beat-locked, colour-able, peak, picture, playful | a burst with an exclamation mark, punching out of a point; bigger on the second step |
| [`icon:door`](library/icon-door.webp) | 2 | 20 | 3 | pulse | beat-locked, colour-able, picture, place, story | shut, ajar, wide open with light in it |
| [`icon:heart_to_sun`](library/icon-heart_to_sun.webp) | 4 | 32 | 5 | spin, zoom | beat-locked, colour-able, love, morph, music, picture | a heart morphs into a speaker cone and then a sun; spin and pump hide the swaps |
| [`icon:way_out`](library/icon-way_out.webp) | 3 | 33 | 5 | pulse, warp | beat-locked, colour-able, morph, picture, story | a box morphs into a doorway and the doorway into the sun |
| [`icon:tunnel`](library/icon-tunnel.webp) | 4 | 25 | 4 | grow | 3d, beat-locked, colour-able, geometry, party, picture, sting | the camera flies down a square tunnel a quarter frame a step; grows out of a point |
| [`icon:dancefloor`](library/icon-dancefloor.webp) | 5 | 53 | 3 | warp, zoom | 3d, beat-locked, colour-able, music, party, peak, people, picture, sting | three dancers on a floor in perspective, changing pose each step |

### Beam patterns (`beam:`, 23)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`beam:beam`](library/beam-beam.webp) | 1 | — | 1 | scan, spin | beam, beat-locked, calm, colour-able, haze, sting | ONE sheet of light, turning and scanning sideways: where everything starts |
| [`beam:twin`](library/beam-twin.webp) | 2 | — | 1 | spin, step, zoom | beam, beat-locked, colour-able, haze, sting | Two sheets: an X that opens to a cross on the half bar, spinning all the while |
| [`beam:sweep`](library/beam-sweep.webp) | 3 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, sting | A rotor blade: one sheet stepping round on the sixteenths, a flash of the accent on each beat |
| [`beam:fan_scan`](library/beam-fan_scan.webp) | 3 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, sting | A fan of beams thrown from side to side on the eighths while it scans across the room |
| [`beam:lattice`](library/beam-lattice.webp) | 4 | — | 1 | scan, step, strobe, zoom | beam, beat-locked, colour-able, haze, peak, sting | The mirrored lattice as an on/off chase at a third of a beat: X, dark, cross, hourglass, dark |
| [`beam:weave`](library/beam-weave.webp) | 4 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, peak, sting | A curtain of finger beams woven with an X on the eighths: upright, X, lying down, cross; scanning |
| [`beam:curtain`](library/beam-curtain.webp) | 3 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, sting | Curtains of vertical beams: the row scans sideways, breathes in on the off-beat and tips over on four |
| [`beam:tunnel`](library/beam-tunnel.webp) | 4 | — | 1 | scan, spin, step | beam, beat-locked, colour-able, haze, sting | Rings rushing outwards on the eighths (a cone that keeps bursting past you); every fourth one the accent |
| [`beam:star_strobe`](library/beam-star_strobe.webp) | 5 | — | 1 | scan, step, strobe, zoom | beam, beat-locked, colour-able, haze, peak, sting | The radial star, on and off at a third of a beat, a notch round every flash |
| [`beam:scissor`](library/beam-scissor.webp) | 3 | — | 1 | flip, scan, step, zoom | beam, beat-locked, colour-able, haze, sting | The X opens and closes on the eighths while it turns; the off-beats squeeze flat (a flip caught edge-on) |
| [`beam:pinwheel`](library/beam-pinwheel.webp) | 4 | — | 1 | spin, step, zoom | beam, beat-locked, colour-able, haze, sting | A pinwheel spinning flat out and pulsing, a new wheel every beat |
| [`beam:rails`](library/beam-rails.webp) | 3 | — | 1 | scan, step, zoom | beam, beat-locked, colour-able, haze, sting | Sheets above and below (a ceiling and a floor) that scan up and down, a box snapping round them |
| [`beam:gate_rush`](library/beam-gate_rush.webp) | 4 | — | 1 | scan, step, zoom | beam, beat-locked, colour-able, geometry, haze, sting | Polygons rushing at you on the eighths, twisting: an octagon tunnel, then squares, then triangles |
| [`beam:star_chase`](library/beam-star_chase.webp) | 4 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, peak, sting | Four stars taking turns on the sixteenths, each a notch round |
| [`beam:iris`](library/beam-iris.webp) | 3 | — | 1 | spin, step, zoom | beam, beat-locked, colour-able, haze, sting | The camera iris and the swirl, spinning fast and breathing; they swap on the half bar |
| [`beam:ladder`](library/beam-ladder.webp) | 3 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, sting | Steps and zigzags that run sideways, flipped over on every beat |
| [`beam:orbit`](library/beam-orbit.webp) | 2 | — | 1 | scan, spin, step | beam, beat-locked, colour-able, haze, sting | Dots of light in orbit: rings of circles drifting on both axes at once (in haze, beams circling the room) |
| [`beam:cross_click`](library/beam-cross_click.webp) | 3 | — | 1 | scan, step, zoom | beam, beat-locked, colour-able, haze, sting | A cross clicking round on the eighths and kicking in size on the beat |
| [`beam:bloom`](library/beam-bloom.webp) | 1 | — | 1 | spin, step, zoom | beam, beat-locked, calm, colour-able, haze, sting | Petals opening and closing while they turn (the quiet look: it breathes, it never stops) |
| [`beam:liquid`](library/beam-liquid.webp) | 1 | — | 1 | scan, spin, warp | beam, beat-locked, calm, colour-able, haze, sting | Liquid sky: one sheet (or a sine) rippling like water, drifting slowly |
| [`beam:spiral`](library/beam-spiral.webp) | 2 | — | 1 | draw-on, spin, zoom | beam, beat-locked, calm, colour-able, haze, sting | A spiral turning and breathing, drawing itself in |
| [`beam:burst`](library/beam-burst.webp) | 5 | — | 1 | scan, step, zoom | beam, beat-locked, colour-able, festive, haze, peak, reserved, sting | Colour as the event: starbursts and rings cut on the sixteenths, a new colour on every one |
| [`beam:take_away`](library/beam-take_away.webp) | 2 | — | 1 | scan, spin, step | beam, beat-locked, colour-able, haze, sting | Thinning out before a drop, a step a beat: the star, a cross, a V, one sheet |

### Text entrances (`text:`, 18)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`text:write`](library/text-write.webp) | 2 | 91 | 1 | pulse, warp | beat-locked, colour-able, needs-text, type | writes itself in, rippling |
| [`text:words`](library/text-words.webp) | 4 | 74 | 4 | grow | beat-locked, colour-able, needs-text, type | a word group every half bar, punching out of a point |
| [`text:stack`](library/text-stack.webp) | 3 | 74 | 3 | pulse, warp | beat-locked, colour-able, needs-text, type | lines stacking up |
| [`text:coin`](library/text-coin.webp) | 3 | 91 | 1 | coin | beat-locked, colour-able, needs-text, type | turning like a coin |
| [`text:wave`](library/text-wave.webp) | 3 | 91 | 1 | warp, zoom | beat-locked, colour-able, needs-text, type | riding a wave |
| [`text:roll`](library/text-roll.webp) | 3 | 91 | 1 | scroll | beat-locked, colour-able, needs-text, type | rolling up the wall |
| [`text:grow`](library/text-grow.webp) | 3 | 93 | 1 | grow | beat-locked, colour-able, needs-text, type | growing out of a point |
| [`text:tilt`](library/text-tilt.webp) | 4 | 91 | 4 | tilt, warp | beat-locked, colour-able, needs-text, type | thrown to a new angle every half bar |
| [`text:chase`](library/text-chase.webp) | 4 | 74 | 4 | pulse, warp, zoom | beat-locked, colour-able, needs-text, type | a colour chase, the colours moving along every half bar |
| [`text:spin`](library/text-spin.webp) | 4 | 93 | 1 | spin | beat-locked, colour-able, needs-text, type | spinning flat on the wall |
| [`text:tumble`](library/text-tumble.webp) | 5 | 91 | 1 | tumble | beat-locked, colour-able, needs-text, type | tumbling on both axes |
| [`text:zoom`](library/text-zoom.webp) | 4 | 74 | 1 | zoom | beat-locked, colour-able, needs-text, type | flying in and out on a zoom |
| [`text:beams`](library/text-beams.webp) | 3 | 103 | 1 | flip | beat-locked, colour-able, needs-text, type | built into the beams: sheets above and below, fans from the corners |
| [`text:hit`](library/text-hit.webp) | 5 | 86 | 1 | pulse | beat-locked, colour-able, needs-text, type | hits, rays bursting round it |
| [`text:echo`](library/text-echo.webp) | 2 | 104 | 1 | pulse | beat-locked, colour-able, needs-text, type | printed twice, a little off, breathing |
| [`text:pulse`](library/text-pulse.webp) | 2 | 93 | 1 | pulse | beat-locked, colour-able, needs-text, type | breathing |
| [`text:whisper`](library/text-whisper.webp) | 1 | 43 | 1 | pulse, warp | beat-locked, colour-able, needs-text, type | small and low, an aside |
| [`text:spell`](library/text-spell.webp) | 3 | 54 | 3 | pulse, still | beat-locked, colour-able, needs-text, type | spelled out on the beat, then the whole word breathes |

### Wrappers (`fx:`, 6)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`fx:double_vision`](library/fx-double_vision.webp) | 3 | 68 | 4 | pulse, warp | beat-locked, colour-able, picture, wrapper | any frame printed twice in two colours, out of register (on=: the look it is applied to) |
| [`fx:gradient`](library/fx-gradient.webp) | 2 | 71 | 1 | coin | colour-able, wrapper | any drawn frame recoloured in bands along x or y (palette=, axis=, on=) |
| [`fx:busy`](library/fx-busy.webp) | 4 | — | 1 | scan, step | beam, beat-locked, colour-able, haze, wrapper | twice the cuts: every lit step followed by itself changed a little (on=, how= pump \| twist \| flip) |
| [`fx:strobe`](library/fx-strobe.webp) | 5 | — | 1 | scan, step, strobe, zoom | beam, beat-locked, colour-able, haze, peak, wrapper | any beam pattern as an on/off chase: every other step goes dark (on=, every=) |
| [`fx:rainbow`](library/fx-rainbow.webp) | 5 | — | 1 | colour-chase, scan, step | beam, beat-locked, festive, haze, reserved, wrapper | any beam pattern in the pictures&#x27; own colours with the colour chase running (on=) |
| [`fx:riser`](library/fx-riser.webp) | 5 | — | 1 | scan, step, strobe | beam, beat-locked, colour-able, haze, peak, wrapper | an accelerating strobe for a build: cuts tightening from 0.3 s to 0.1 s, ending dark (on=) |

### Haze looks (`haze:`, 23)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`haze:light_sheet_sweep`](library/haze-light_sheet_sweep.webp) | 3 | 6 | 1 | scroll | beam, colour-able, haze | light sheet sweep (sweep y) |
| [`haze:scanning_wall`](library/haze-scanning_wall.webp) | 3 | 6 | 1 | scroll | beam, colour-able, haze | scanning wall (sweep x) |
| [`haze:liquid_sky`](library/haze-liquid_sky.webp) | 2 | 6 | 1 | warp | beam, colour-able, haze | liquid sky (ripple) |
| [`haze:fan_swing`](library/haze-fan_swing.webp) | 4 | 18 | 1 | coin | beam, colour-able, haze | fan swing (swing) |
| [`haze:scissor_planes`](library/haze-scissor_planes.webp) | 4 | 10 | 1 | flip | beam, colour-able, haze | scissor planes (scissor) |
| [`haze:breathing_cone`](library/haze-breathing_cone.webp) | 2 | 37 | 1 | zoom | beam, colour-able, haze | breathing cone (breathe) |
| [`haze:tunnel`](library/haze-tunnel.webp) | 3 | 87 | 1 | zoom | beam, colour-able, haze | tunnel (breathe) |
| [`haze:beam_sweep`](library/haze-beam_sweep.webp) | 4 | 18 | 1 | scroll | beam, colour-able, haze | beam sweep (sweep x) |
| [`haze:beam_vortex`](library/haze-beam_vortex.webp) | 5 | 24 | 1 | coin | beam, colour-able, haze | beam vortex (swing fast) |
| [`haze:ceiling_and_floor`](library/haze-ceiling_and_floor.webp) | 1 | 12 | 1 | warp | beam, colour-able, haze | ceiling and floor (swell) |
| [`haze:ladder_climb`](library/haze-ladder_climb.webp) | 3 | 15 | 1 | scroll | beam, colour-able, haze | ladder climb (sweep y) |
| [`haze:laser_harp`](library/haze-laser_harp.webp) | 2 | 21 | 1 | warp | beam, colour-able, haze | laser harp (ripple) |
| [`haze:harp_sweep`](library/haze-harp_sweep.webp) | 4 | 15 | 1 | scroll | beam, colour-able, haze | harp sweep (sweep x fast) |
| [`haze:searchlights`](library/haze-searchlights.webp) | 3 | 8 | 1 | coin | beam, colour-able, haze | searchlights (swing) |
| [`haze:portal`](library/haze-portal.webp) | 3 | 15 | 1 | zoom | beam, colour-able, haze | portal (breathe) |
| [`haze:triangle_corridor`](library/haze-triangle_corridor.webp) | 4 | 12 | 1 | coin | beam, colour-able, haze | triangle corridor (swing fast) |
| [`haze:rolling_swell`](library/haze-rolling_swell.webp) | 1 | 25 | 1 | scroll | beam, colour-able, haze | rolling swell (sweep x) |
| [`haze:double_helix`](library/haze-double_helix.webp) | 3 | 50 | 1 | scroll | beam, colour-able, haze | double helix (sweep x) |
| [`haze:helix_storm`](library/haze-helix_storm.webp) | 5 | 50 | 1 | coin, warp | beam, colour-able, haze | helix storm (storm) |
| [`haze:three_planes`](library/haze-three_planes.webp) | 4 | 12 | 1 | coin | beam, colour-able, haze | three planes (swing) |
| [`haze:sunburst_breathe`](library/haze-sunburst_breathe.webp) | 3 | 28 | 1 | zoom | beam, colour-able, haze | sunburst breathe (breathe slow) |
| [`haze:gateway`](library/haze-gateway.webp) | 2 | 14 | 1 | zoom | beam, colour-able, haze | gateway (breathe slow) |
| [`haze:corkscrew`](library/haze-corkscrew.webp) | 3 | 57 | 1 | coin | beam, colour-able, haze | corkscrew (swing) |

### Geometry (`geo:`, 34)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`geo:lissajous_3_2`](library/geo-lissajous_3_2.webp) | 2 | 91 | 1 | warp | calm, colour-able, geometry | lissajous 3 2 (warp) |
| [`geo:lissajous_5_4`](library/geo-lissajous_5_4.webp) | 3 | 121 | 1 | coin | colour-able, geometry | lissajous 5 4 (coin) |
| [`geo:lissajous_knot`](library/geo-lissajous_knot.webp) | 3 | 111 | 1 | coin, warp | colour-able, geometry | lissajous knot (swirl) |
| [`geo:rose_5`](library/geo-rose_5.webp) | 3 | 101 | 1 | zoom | colour-able, geometry | rose 5 (zoom) |
| [`geo:rose_4`](library/geo-rose_4.webp) | 3 | 131 | 1 | coin | colour-able, geometry | rose 4 (coin) |
| [`geo:rose_3`](library/geo-rose_3.webp) | 2 | 71 | 1 | warp | calm, colour-able, geometry, haze | rose 3 (warp) |
| [`geo:spirograph_8_3`](library/geo-spirograph_8_3.webp) | 3 | 121 | 1 | coin | colour-able, geometry | spirograph 8 3 (coin) |
| [`geo:spirograph_7_2`](library/geo-spirograph_7_2.webp) | 4 | 111 | 1 | tumble | colour-able, geometry, peak | spirograph 7 2 (tumble) |
| [`geo:spirograph_5_2`](library/geo-spirograph_5_2.webp) | 2 | 81 | 1 | warp | calm, colour-able, geometry | spirograph 5 2 (warp) |
| [`geo:star_7_3`](library/geo-star_7_3.webp) | 4 | 8 | 1 | coin | colour-able, geometry, haze, peak | star 7 3 (coin fast) |
| [`geo:star_8_3`](library/geo-star_8_3.webp) | 4 | 9 | 1 | zoom | colour-able, geometry, haze | star 8 3 (zoom) |
| [`geo:star_9_4`](library/geo-star_9_4.webp) | 5 | 10 | 1 | tumble, warp | colour-able, geometry, peak | star 9 4 (chaos) |
| [`geo:pentagram`](library/geo-pentagram.webp) | 3 | 6 | 1 | flip | colour-able, geometry, haze | pentagram (flip) |
| [`geo:spiral`](library/geo-spiral.webp) | 2 | 71 | 1 | coin | calm, colour-able, geometry, haze | spiral (coin) |
| [`geo:spiral_melt`](library/geo-spiral_melt.webp) | 4 | 91 | 1 | warp | colour-able, geometry, peak | spiral melt (melt) |
| [`geo:infinity`](library/geo-infinity.webp) | 1 | 49 | 1 | warp | calm, colour-able, geometry, haze | infinity (warp) |
| [`geo:infinity_flip`](library/geo-infinity_flip.webp) | 3 | 49 | 1 | flip | colour-able, geometry, haze | infinity flip (flip) |
| [`geo:cinquefoil`](library/geo-cinquefoil.webp) | 3 | 111 | 1 | coin | colour-able, geometry | cinquefoil (coin) |
| [`geo:torus_3_7`](library/geo-torus_3_7.webp) | 4 | 131 | 1 | tumble | colour-able, geometry, peak | torus 3 7 (tumble) |
| [`geo:trefoil`](library/geo-trefoil.webp) | 2 | 81 | 1 | warp | calm, colour-able, geometry | trefoil (warp) |
| [`geo:nested_squares`](library/geo-nested_squares.webp) | 3 | 25 | 1 | zoom | colour-able, geometry, haze | nested squares (zoom) |
| [`geo:nested_triangles`](library/geo-nested_triangles.webp) | 4 | 20 | 1 | coin | colour-able, geometry, haze, peak | nested triangles (coin fast) |
| [`geo:nested_hexagons`](library/geo-nested_hexagons.webp) | 3 | 28 | 1 | warp | colour-able, geometry, haze | nested hexagons (warp) |
| [`geo:cube`](library/geo-cube.webp) | 3 | 13 | 1 | tumble | colour-able, geometry, haze | cube (tumble) |
| [`geo:atom`](library/geo-atom.webp) | 3 | 87 | 1 | coin | colour-able, geometry, haze | atom (coin) |
| [`geo:horizon_grid`](library/geo-horizon_grid.webp) | 2 | 24 | 1 | warp | calm, colour-able, geometry, haze | horizon grid (warp) |
| [`geo:horizon_grid_run`](library/geo-horizon_grid_run.webp) | 4 | 24 | 1 | scroll | colour-able, geometry, haze | horizon grid run (rise) |
| [`geo:waves_flow`](library/geo-waves_flow.webp) | 1 | 75 | 1 | scroll | calm, colour-able, geometry, haze | waves flow (drift) |
| [`geo:waves_storm`](library/geo-waves_storm.webp) | 4 | 75 | 1 | warp | colour-able, geometry, haze, peak | waves storm (melt) |
| [`geo:moire`](library/geo-moire.webp) | 2 | 24 | 1 | warp | calm, colour-able, geometry, haze | moire (warp) |
| [`geo:moire_flip`](library/geo-moire_flip.webp) | 4 | 28 | 1 | flip | colour-able, geometry, haze | moire flip (flip) |
| [`geo:gem`](library/geo-gem.webp) | 3 | 22 | 1 | coin | colour-able, geometry, haze | gem (coin) |
| [`geo:target`](library/geo-target.webp) | 3 | 81 | 1 | zoom | colour-able, geometry, haze | target (zoom) |
| [`geo:target_cool`](library/geo-target_cool.webp) | 2 | 81 | 1 | warp | calm, colour-able, geometry, haze | target cool (warp) |

### The reel (`reel:`, 28)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`reel:star_double`](library/reel-star_double.webp) | 4 | — | 1 | step | beam, colour-able, haze, peak, pulse-120, sting | eight beams doubled to sixteen on the off-beat (120 BPM pulse) |
| [`reel:one_beam`](library/reel-one_beam.webp) | 1 | — | 1 | step | beam, calm, colour-able, haze, pulse-120, sting | one blue sheet turning a notch a beat (120 BPM pulse) |
| [`reel:scissor`](library/reel-scissor.webp) | 3 | — | 1 | step | beam, colour-able, haze, pulse-120, sting | an X opening and closing on the beat (120 BPM pulse) |
| [`reel:weave`](library/reel-weave.webp) | 4 | — | 1 | step | beam, colour-able, haze, peak, pulse-120, sting | a curtain woven into a lattice on the eighths (120 BPM pulse) |
| [`reel:curtain_chase`](library/reel-curtain_chase.webp) | 3 | — | 1 | step | beam, colour-able, haze, pulse-120, sting | a curtain of beams, colour stepping on the beat (120 BPM pulse) |
| [`reel:tunnel`](library/reel-tunnel.webp) | 4 | — | 1 | step | beam, colour-able, haze, pulse-120, sting | rings rushing outwards, two a beat (120 BPM pulse) |
| [`reel:gate_rush`](library/reel-gate_rush.webp) | 4 | — | 1 | step | colour-able, geometry, haze, pulse-120, sting | octagons rushing at you on the eighths (120 BPM pulse) |
| [`reel:star_pump`](library/reel-star_pump.webp) | 4 | — | 1 | step | beam, colour-able, haze, peak, pulse-120, sting | a star punching on the beat (120 BPM pulse) |
| [`reel:star_burst`](library/reel-star_burst.webp) | 4 | — | 1 | step | beam, colour-able, haze, pulse-120, sting | a star exploding from a point, then clicking round (120 BPM pulse) |
| [`reel:supernova`](library/reel-supernova.webp) | 5 | — | 1 | step | colour-able, festive, pulse-120, reserved, sting | starbursts and rainbow rings on the pulse (120 BPM pulse) |
| [`reel:rainbow_cross`](library/reel-rainbow_cross.webp) | 5 | — | 1 | step | colour-able, festive, pulse-120, reserved, sting | a cross in a new colour every beat (120 BPM pulse) |
| [`reel:rainbow_fan`](library/reel-rainbow_fan.webp) | 5 | — | 1 | step | colour-able, festive, pulse-120, reserved, sting | the fan thrown over on the beat, every colour (120 BPM pulse) |
| [`reel:rainbow_star_chase`](library/reel-rainbow_star_chase.webp) | 5 | — | 1 | step | colour-able, festive, pulse-120, reserved, sting | stars taking turns on the eighths (120 BPM pulse) |
| [`reel:rainbow_curtain`](library/reel-rainbow_curtain.webp) | 4 | — | 1 | step | colour-able, festive, pulse-120, reserved, sting | the curtain in every colour (120 BPM pulse) |
| [`reel:lattice`](library/reel-lattice.webp) | 3 | 16 | 1 | flip | beam, colour-able, haze | drawn beams: lattice |
| [`reel:lattice_dense`](library/reel-lattice_dense.webp) | 4 | 24 | 1 | flip | beam, colour-able, haze | drawn beams: lattice dense |
| [`reel:curtain`](library/reel-curtain.webp) | 2 | 18 | 1 | warp | beam, colour-able, haze | drawn beams: curtain |
| [`reel:curtain_rainbow`](library/reel-curtain_rainbow.webp) | 3 | 18 | 1 | warp | beam, colour-able, haze | drawn beams: curtain rainbow |
| [`reel:radial_star`](library/reel-radial_star.webp) | 4 | 16 | 1 | spin | beam, colour-able, haze | drawn beams: radial star |
| [`reel:rainbow_star`](library/reel-rainbow_star.webp) | 5 | 32 | 1 | spin | beam, colour-able, haze | drawn beams: rainbow star |
| [`reel:gate`](library/reel-gate.webp) | 2 | 16 | 1 | coin | beam, colour-able, haze | drawn beams: gate |
| [`reel:arcs`](library/reel-arcs.webp) | 2 | 34 | 1 | flip | beam, colour-able, haze | drawn beams: arcs |
| [`reel:wavy_ring`](library/reel-wavy_ring.webp) | 2 | 55 | 1 | warp | beam, colour-able, haze | drawn beams: wavy ring |
| [`reel:single_beam`](library/reel-single_beam.webp) | 1 | 2 | 1 | warp | beam, colour-able, haze | drawn beams: one beam from the corner to the middle of the wall |
| [`reel:corner_beams`](library/reel-corner_beams.webp) | 2 | 12 | 1 | flip | beam, colour-able, haze | drawn beams: beams rising from both bottom corners |
| [`reel:cross_curtain`](library/reel-cross_curtain.webp) | 3 | 16 | 1 | coin | beam, colour-able, haze | drawn beams: an X from the corners behind two curtains of beams |
| [`reel:ring_and_posts`](library/reel-ring_and_posts.webp) | 2 | 41 | 1 | zoom | beam, colour-able, haze | drawn beams: a ring between posts: a cone inside a curtain |
| [`reel:rails`](library/reel-rails.webp) | 2 | 8 | 1 | scroll | beam, colour-able, haze | drawn beams: sheets above and below: a ceiling and a floor |

### Keyframed sequences (`seq:`, 38)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`seq:heartbeat`](library/seq-heartbeat.webp) | 2 | — | 1 | step | calm, party | red heart beating lub-dub |
| [`seq:ripple`](library/seq-ripple.webp) | 3 | — | 1 | step | calm, geometry, haze | rainbow rings blooming outwards |
| [`seq:warp`](library/seq-warp.webp) | 5 | — | 1 | step | geometry, haze, peak | starburst rushing at you (hyperspace) |
| [`seq:tick_tock`](library/seq-tick_tock.webp) | 2 | — | 1 | step | festive, time | star ticking round like a clock hand |
| [`seq:kaleidoscope`](library/seq-kaleidoscope.webp) | 3 | — | 1 | step | geometry, party | flowers stepping round as a mandala |
| [`seq:polygon_morph`](library/seq-polygon_morph.webp) | 3 | — | 1 | step | geometry | shapes growing extra sides |
| [`seq:firework`](library/seq-firework.webp) | 4 | — | 1 | colour-chase, step | festive, peak | launch, burst, sparkle, fade |
| [`seq:strobe_cuts`](library/seq-strobe_cuts.webp) | 5 | — | 1 | step | party, peak | 16 shapes cut on the beat |
| [`seq:spiral_breath`](library/seq-spiral_breath.webp) | 2 | — | 1 | spin, step | calm, geometry, haze | spinning spiral breathing in and out |
| [`seq:lighthouse`](library/seq-lighthouse.webp) | 1 | — | 1 | step | beam, calm, haze | one white sheet turning slowly |
| [`seq:blade`](library/seq-blade.webp) | 4 | — | 1 | step | beam, haze, peak | a blue sheet spinning like a rotor |
| [`seq:blade_duel`](library/seq-blade_duel.webp) | 4 | — | 1 | step | beam, geometry, haze | a cross of two sheets turning |
| [`seq:metronome`](library/seq-metronome.webp) | 2 | — | 1 | step | beam, haze, time | a sheet rocking left and right |
| [`seq:tunnel_run`](library/seq-tunnel_run.webp) | 5 | — | 1 | step | beam, haze, peak | rings rushing past (tunnel flight) |
| [`seq:tunnel_fall`](library/seq-tunnel_fall.webp) | 4 | — | 1 | step | beam, haze | rings collapsing into the distance |
| [`seq:cone_breath`](library/seq-cone_breath.webp) | 1 | — | 1 | step | beam, calm, haze | a cone of light breathing |
| [`seq:octagon_gate`](library/seq-octagon_gate.webp) | 5 | — | 1 | step | geometry, haze, peak | twisting polygon tunnel |
| [`seq:fan_build`](library/seq-fan_build.webp) | 3 | — | 1 | spin, step | beam, haze | beams multiply into a spinning star |
| [`seq:finger_beams`](library/seq-finger_beams.webp) | 3 | — | 1 | step | beam, haze | row of finger beams, colour chase |
| [`seq:liquid_sky`](library/seq-liquid_sky.webp) | 1 | — | 1 | step, warp | beam, calm, haze | a sheet overhead swelling like water |
| [`seq:cross_to_star`](library/seq-cross_to_star.webp) | 3 | — | 1 | step | geometry, haze | cross opening into a star as it turns |
| [`seq:iris`](library/seq-iris.webp) | 4 | — | 1 | step | reserved | ring closing faster and faster |
| [`seq:supernova`](library/seq-supernova.webp) | 5 | — | 1 | step | festive, reserved | starburst then rings blooming |
| [`seq:seconds_ring`](library/seq-seconds_ring.webp) | 2 | — | 1 | step | geometry, time | twelve markers ticking round |
| [`seq:volley_gold`](library/seq-volley_gold.webp) | 4 | — | 1 | step | festive, reserved | two shells, gold then red |
| [`seq:volley_cool`](library/seq-volley_cool.webp) | 4 | — | 1 | step | festive, reserved | two shells, blue then violet |
| [`seq:crackle`](library/seq-crackle.webp) | 5 | — | 1 | step | festive, reserved | white starbursts popping |
| [`seq:galaxy`](library/seq-galaxy.webp) | 2 | — | 1 | draw-on, spin, step | calm, geometry, haze | spiral draws itself, spins up, shrinks away |
| [`seq:star_morph`](library/seq-star_morph.webp) | 3 | — | 1 | step | geometry, party | stars taking turns |
| [`seq:flower_clock`](library/seq-flower_clock.webp) | 2 | — | 1 | step | calm, geometry | petals opening and closing |
| [`seq:pulse_grid`](library/seq-pulse_grid.webp) | 3 | — | 1 | step | geometry, haze | dots of light multiplying |
| [`seq:square_dance`](library/seq-square_dance.webp) | 4 | — | 1 | step | geometry, haze, party | a square turning in quarter-beats |
| `seq:stampede` | 4 | — | 1 | scan, step | animal, safari, vendor | the herd gallops past |
| `seq:flock` | 2 | — | 1 | flip, scan, step | animal, calm, safari, vendor | birds wheeling overhead |
| `seq:night_hunt` | 3 | — | 1 | scan, step, warp | animal, safari, vendor | bats, lizard, snake, the big cat, lightning |
| `seq:waterhole` | 2 | — | 1 | step | animal, calm, safari, vendor | flamingo, grazer, leaping fish, ripples |
| [`seq:dust_devil`](library/seq-dust_devil.webp) | 2 | — | 1 | scan, spin, step, warp | calm, haze, safari | a whirlwind wandering the plain |
| [`seq:serpent`](library/seq-serpent.webp) | 2 | — | 1 | scan, step, warp | calm, safari | a sine wave that slithers |

### Logo and party name (`logo:`, 29)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`logo:knot`](library/logo-knot.webp) | 2 | 73 | 1 | coin | brand, colour-able, knot | the mark, turning like a coin |
| [`logo:knot_gradient`](library/logo-knot_gradient.webp) | 2 | 73 | 1 | warp | brand, calm, colour-able, knot | the mark in a gradient, a slow wave through it |
| [`logo:knot_echo`](library/logo-knot_echo.webp) | 4 | 140 | 1 | zoom | brand, colour-able, knot | offset print: the mark twice, a little apart, on a zoom pulse |
| [`logo:knot_badge`](library/logo-knot_badge.webp) | 3 | 110 | 1 | coin | brand, colour-able, knot | the mark in a ring, like an enamel pin, turning |
| [`logo:knot_viewfinder`](library/logo-knot_viewfinder.webp) | 3 | 85 | 1 | zoom | brand, colour-able, knot | the mark in four corner brackets, on a zoom pulse |
| [`logo:knot_pair`](library/logo-knot_pair.webp) | 3 | 126 | 1 | scroll | brand, colour-able, knot | two marks scrolling past like a logo band |
| [`logo:knot_halo`](library/logo-knot_halo.webp) | 3 | 97 | 1 | zoom | brand, colour-able, knot | the mark radiating short rays, pulsing |
| [`logo:knot_hexagon`](library/logo-knot_hexagon.webp) | 3 | 86 | 1 | coin | brand, colour-able, knot | the mark in a hexagon, turning |
| [`logo:knot_diamond`](library/logo-knot_diamond.webp) | 4 | 82 | 1 | tumble | brand, colour-able, knot, peak | the mark in a diamond, tumbling |
| [`logo:knot_target`](library/logo-knot_target.webp) | 3 | 127 | 1 | zoom | brand, colour-able, haze, knot | the mark at the end of a tunnel of rings |
| [`logo:knot_rainbow`](library/logo-knot_rainbow.webp) | 5 | 73 | 1 | coin | brand, colour-able, festive, knot, reserved | the mark in every colour, turning |
| [`logo:knot_roundel`](library/logo-knot_roundel.webp) | 3 | 122 | 1 | zoom | brand, colour-able, knot, needs-text | the mark with a short word arched over it |
| [`logo:wordmark`](library/logo-wordmark.webp) | 2 | 19 | 1 | warp | brand, calm, colour-able, type | the wordmark, a slow wave through it |
| [`logo:lockup`](library/logo-lockup.webp) | 2 | 81 | 1 | warp | brand, colour-able, knot, type | the mark over the wordmark: the full signature |
| [`logo:year_lockup`](library/logo-year_lockup.webp) | 3 | 122 | 1 | coin | brand, colour-able, knot, needs-text, time | the mark over a year, turning |
| [`logo:party_lockup`](library/logo-party_lockup.webp) | 2 | 60 | 1 | coin | brand, colour-able, party, type | the party name in two lines, turning like a coin |
| [`logo:party_stack`](library/logo-party_stack.webp) | 3 | 60 | 1 | flip | brand, colour-able, party, type | the party name stacked, big editorial type, flipping |
| [`logo:party_ticker`](library/logo-party_ticker.webp) | 3 | 60 | 1 | scroll | brand, colour-able, party, type | the party name as a ticker |
| [`logo:name_ring`](library/logo-name_ring.webp) | 2 | 139 | 1 | coin | brand, colour-able, party, type | the party name round a ring, like a record label |
| [`logo:name_crawl`](library/logo-name_crawl.webp) | 2 | 60 | 1 | warp | brand, colour-able, party, type | the party name as a title crawl, rippling |
| [`logo:name_echo`](library/logo-name_echo.webp) | 3 | 57 | 1 | flip | brand, colour-able, party, type | the first word three times: a poster |
| [`logo:initial_badge`](library/logo-initial_badge.webp) | 3 | 27 | 1 | zoom | brand, colour-able, party, type | the party&#x27;s initial in a hexagon |
| [`logo:ring_text`](library/logo-ring_text.webp) | 2 | 160 | 1 | coin | brand, colour-able, needs-text, type | any words bent round a ring |
| [`logo:wall_beam`](library/logo-wall_beam.webp) | 3 | 75 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_corners`](library/logo-wall_corners.webp) | 3 | 85 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_outline`](library/logo-wall_outline.webp) | 3 | 128 | 1 | warp | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_cross`](library/logo-wall_cross.webp) | 3 | 89 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_ring`](library/logo-wall_ring.webp) | 3 | 114 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_arcs`](library/logo-wall_arcs.webp) | 3 | 107 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |

### Safari (`safari:`, 10)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`safari:eyes`](library/safari-eyes.webp) | 1 | 38 | 1 | flip | animal, calm, colour-able, dark, safari | a pair of eyes that blink |
| [`safari:eyes_many`](library/safari-eyes_many.webp) | 1 | 114 | 1 | flip | animal, calm, colour-able, dark, safari | three pairs of eyes, blinking |
| [`safari:eyes_close`](library/safari-eyes_close.webp) | 2 | 38 | 1 | flip | animal, colour-able, dark, safari | one pair, very close |
| [`safari:flock`](library/safari-flock.webp) | 2 | 35 | 1 | scroll, warp | animal, calm, colour-able, safari | a flock crossing the wall, wings working |
| [`safari:scattered_birds`](library/safari-scattered_birds.webp) | 2 | 30 | 1 | scroll | animal, calm, colour-able, safari | scattered birds drifting across |
| [`safari:grass`](library/safari-grass.webp) | 2 | 45 | 1 | warp | calm, colour-able, safari | wind in the tall grass |
| [`safari:rain`](library/safari-rain.webp) | 3 | 28 | 1 | scroll | colour-able, haze, safari | rain falling |
| [`safari:fireflies`](library/safari-fireflies.webp) | 1 | 18 | 1 | coin, warp | calm, colour-able, dark, haze, safari | fireflies hovering |
| [`safari:tracks`](library/safari-tracks.webp) | 2 | 75 | 5 | still | animal, colour-able, dark, safari | paw prints appearing one at a time |
| [`safari:sun`](library/safari-sun.webp) | 2 | 43 | 5 | still, warp | calm, dawn, safari | the sun climbing over the horizon, then shimmering |

### Countdown graphics (`nye:`, 9)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`nye:clock_face`](library/nye-clock_face.webp) | 2 | 64 | 1 | coin | colour-able, time | a clock at 11:59, turning slowly |
| [`nye:digit`](library/nye-digit.webp) | 3 | 42 | 1 | coin | colour-able, needs-text, time | a countdown digit in a ring (45 points: on the wall in under half a second) |
| [`nye:two_lines`](library/nye-two_lines.webp) | 2 | 145 | 1 | coin | colour-able, needs-text, time, type | two centred lines sharing one frame (TOP\|BOTTOM), turning |
| [`nye:peony`](library/nye-peony.webp) | 5 | 81 | 1 | zoom | colour-able, festive, firework, reserved | a firework peony on a zoom pulse |
| [`nye:giant_burst`](library/nye-giant_burst.webp) | 5 | 96 | 1 | zoom | colour-able, festive, firework, peak, reserved | the finale burst, fast zoom |
| [`nye:willow`](library/nye-willow.webp) | 4 | 69 | 1 | scroll | colour-able, festive, firework, reserved | a willow burst: sparks bent down by gravity, falling |
| [`nye:lightning`](library/nye-lightning.webp) | 5 | 38 | 1 | grow | colour-able, peak | a forked lightning bolt punching out of a point |
| [`nye:year_rainbow`](library/nye-year_rainbow.webp) | 5 | 106 | 1 | tumble, warp | colour-able, festive, needs-text, reserved, time, type | the year, a colour a digit, on a chaos spin |
| [`nye:happy_new_year`](library/nye-happy_new_year.webp) | 4 | 96 | 1 | warp | colour-able, festive, reserved, type | HAPPY NEW YEAR, a colour a word, rippling |

### Scenes (`scene:`, 68)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`scene:crossfire`](library/scene-crossfire.webp) | 4 | 24 | 5 | coin, flip, scroll, step | beam, haze, peak | crossfire: a beam scene |
| [`scene:haze_calm`](library/scene-haze_calm.webp) | 2 | 37 | 2 | warp, zoom | beam, calm, haze | haze calm: a beam scene |
| [`scene:haze_sweep`](library/scene-haze_sweep.webp) | 4 | 37 | 4 | coin, flip, scroll, zoom | beam, haze | haze sweep: a beam scene |
| [`scene:beam_storm`](library/scene-beam_storm.webp) | 5 | 87 | 4 | coin, scroll, zoom | beam, haze, peak | beam storm: a beam scene |
| [`scene:horizon_line`](library/scene-horizon_line.webp) | 1 | 6 | 3 | scroll, still, warp | beam, calm, haze | horizon line: a beam scene |
| [`scene:liquid_sky_suite`](library/scene-liquid_sky_suite.webp) | 1 | 25 | 4 | scroll, step, warp | beam, calm, haze | liquid sky suite: a beam scene |
| [`scene:cone_suite`](library/scene-cone_suite.webp) | 2 | 87 | 4 | scan, step, still, zoom | beam, calm, haze | cone suite: a beam scene |
| [`scene:lighthouse_keeper`](library/scene-lighthouse_keeper.webp) | 3 | 12 | 4 | coin, step | beam, haze | lighthouse keeper: a beam scene |
| [`scene:laser_harp`](library/scene-laser_harp.webp) | 3 | 21 | 4 | scroll, step, still, warp | beam, haze | laser harp: a beam scene |
| [`scene:tunnel_vision`](library/scene-tunnel_vision.webp) | 4 | 87 | 6 | step, still, warp, zoom | beam, geometry, haze | tunnel vision: a beam scene |
| [`scene:searchlight_sweep`](library/scene-searchlight_sweep.webp) | 3 | 28 | 5 | coin, spin, step, still, zoom | beam, haze | searchlight sweep: a beam scene |
| [`scene:helix_lab`](library/scene-helix_lab.webp) | 3 | 57 | 4 | coin, scroll, warp | beam, geometry, haze | helix lab: a beam scene |
| [`scene:blade_storm`](library/scene-blade_storm.webp) | 5 | 18 | 6 | coin, step | beam, haze, peak | blade storm: a beam scene |
| [`scene:ladder_to_the_ceiling`](library/scene-ladder_to_the_ceiling.webp) | 2 | 15 | 4 | scroll, still, zoom | beam, calm, haze | ladder to the ceiling: a beam scene |
| [`scene:spin_cycle`](library/scene-spin_cycle.webp) | 4 | 121 | 4 | step, tumble, warp, zoom | geometry, peak | spin cycle: a geometry scene |
| [`scene:still_life`](library/scene-still_life.webp) | 1 | 81 | 3 | still, warp | calm, geometry, haze | Energy 1: one figure, almost still |
| [`scene:oscilloscope`](library/scene-oscilloscope.webp) | 2 | 121 | 4 | coin, still, warp | calm, geometry | oscilloscope: a geometry scene |
| [`scene:spirograph_set`](library/scene-spirograph_set.webp) | 3 | 121 | 3 | coin, tumble, warp | geometry | spirograph set: a geometry scene |
| [`scene:knot_theory`](library/scene-knot_theory.webp) | 3 | 131 | 5 | coin, tumble, warp | brand, geometry, knot | Loops and knots of rising complexity, ending on the host&#x27;s own |
| [`scene:star_school`](library/scene-star_school.webp) | 4 | 10 | 5 | coin, flip, step, still, tumble, warp | geometry, haze | star school: a geometry scene |
| [`scene:op_art`](library/scene-op_art.webp) | 3 | 28 | 5 | coin, step, still, warp, zoom | geometry, haze | op art: a geometry scene |
| [`scene:deep_field`](library/scene-deep_field.webp) | 2 | 91 | 4 | coin, draw-on, spin, step, warp | calm, geometry, haze | deep field: a geometry scene |
| [`scene:grid_runner`](library/scene-grid_runner.webp) | 4 | 81 | 4 | scroll, step, warp, zoom | geometry, haze | grid runner: a geometry scene |
| [`scene:wave_pool`](library/scene-wave_pool.webp) | 2 | 75 | 4 | scroll, warp | calm, geometry, haze | wave pool: a geometry scene |
| [`scene:rose_garden`](library/scene-rose_garden.webp) | 3 | 131 | 5 | coin, step, warp, zoom | geometry | rose garden: a geometry scene |
| [`scene:atomic`](library/scene-atomic.webp) | 3 | 87 | 4 | coin, step, tumble | geometry, haze | atomic: a geometry scene |
| [`scene:mandala_pulse`](library/scene-mandala_pulse.webp) | 5 | — | 4 | colour-chase, spin, step, zoom | geometry, peak | mandala pulse: a geometry scene |
| [`scene:clockwork`](library/scene-clockwork.webp) | 2 | — | 4 | step | geometry, time | clockwork: a geometry scene |
| [`scene:knot_overdrive`](library/scene-knot_overdrive.webp) | 4 | 140 | 4 | coin, tumble, zoom | brand, knot, peak | knot overdrive: a knot scene |
| [`scene:knot_still`](library/scene-knot_still.webp) | 1 | 73 | 2 | still, warp | brand, calm, knot | Energy 1: the mark, barely moving |
| [`scene:name_storm`](library/scene-name_storm.webp) | 4 | 60 | 4 | still, tumble, zoom | brand, party, peak, type | name storm: a type scene |
| [`scene:signature_reveal`](library/scene-signature_reveal.webp) | 2 | 81 | 3 | coin, still | brand, party, type | signature reveal: a type scene |
| [`scene:viewfinder`](library/scene-viewfinder.webp) | 3 | 85 | 2 | still, zoom | brand, knot | viewfinder: a knot scene |
| [`scene:echo`](library/scene-echo.webp) | 4 | 140 | 2 | warp, zoom | brand, knot | echo: a knot scene |
| [`scene:badge`](library/scene-badge.webp) | 3 | 110 | 1 | coin | brand, knot | badge: a knot scene |
| [`scene:ticker`](library/scene-ticker.webp) | 3 | 126 | 2 | scroll | brand, party, type | ticker: a type scene |
| [`scene:stack`](library/scene-stack.webp) | 3 | 60 | 2 | flip, still | brand, party, type | stack: a type scene |
| [`scene:knot_ignition`](library/scene-knot_ignition.webp) | 3 | 73 | 6 | coin, still, zoom | brand, knot | Still, then faster and faster, a dark beat, and the mark returns in colour: one look with an arc |
| [`scene:knot_build`](library/scene-knot_build.webp) | 2 | 97 | 5 | still, zoom | brand, knot | knot build: a knot scene |
| [`scene:knot_gallery`](library/scene-knot_gallery.webp) | 3 | 127 | 3 | coin, tumble, zoom | brand, knot | knot gallery: a knot scene |
| [`scene:knot_spectrum`](library/scene-knot_spectrum.webp) | 5 | 73 | 3 | coin, still, tumble, warp | brand, knot, reserved | After midnight only: the mark in every colour |
| [`scene:kinetic_name`](library/scene-kinetic_name.webp) | 3 | 60 | 3 | coin, still | brand, party, type | The party name one word per beat, then whole |
| [`scene:record_label`](library/scene-record_label.webp) | 2 | 139 | 2 | coin, still | brand, party, type | record label: a type scene |
| [`scene:title_crawl`](library/scene-title_crawl.webp) | 2 | 60 | 2 | still, warp | brand, party, type | The name as a title card that grows down the page (small to large), then ripples |
| [`scene:poster`](library/scene-poster.webp) | 3 | 57 | 3 | flip, still, zoom | brand, party, type | poster: a type scene |
| [`scene:wave_ticker`](library/scene-wave_ticker.webp) | 3 | 60 | 1 | scroll, warp | brand, party, type | wave ticker: a type scene |
| [`scene:eyes_in_the_dark`](library/scene-eyes_in_the_dark.webp) | 1 | 114 | 3 | flip | calm, dark, safari | eyes in the dark: a safari scene |
| [`scene:night_tracks`](library/scene-night_tracks.webp) | 2 | 75 | 7 | flip, still | animal, dark, safari, vendor | night tracks: a safari scene |
| [`scene:great_migration`](library/scene-great_migration.webp) | 3 | 35 | 5 | flip, scan, scroll, spin, step, warp | animal, safari, vendor | great migration: a safari scene |
| [`scene:savanna_sunrise`](library/scene-savanna_sunrise.webp) | 2 | 43 | 8 | scroll, step, still, warp | calm, dawn, safari, vendor | savanna sunrise: a safari scene |
| [`scene:savanna_sunset`](library/scene-savanna_sunset.webp) | 1 | 43 | 7 | flip, still, warp | calm, dusk, safari | savanna sunset: a safari scene |
| [`scene:tall_grass`](library/scene-tall_grass.webp) | 2 | 45 | 4 | flip, scan, step, warp | animal, calm, safari, vendor | tall grass: a safari scene |
| [`scene:storm_on_the_plain`](library/scene-storm_on_the_plain.webp) | 3 | 28 | 6 | coin, colour-chase, scan, scroll, spin, step, still, warp | haze, safari, vendor | storm on the plain: a safari scene |
| [`scene:fireflies_at_dusk`](library/scene-fireflies_at_dusk.webp) | 1 | 38 | 3 | coin, flip, warp | calm, dark, haze, safari | fireflies at dusk: a safari scene |
| `scene:creature_feature` | 3 | — | 5 | flip, scan, still | animal, safari, vendor | creature feature: a safari scene |
| [`scene:draw_ask`](library/scene-draw_ask.webp) | 3 | 88 | 8 | still, warp | draw, sign, signage | draw ask: a sign scene |
| [`scene:draw_portrait`](library/scene-draw_portrait.webp) | 2 | 99 | 12 | still, warp | draw, sign, signage | draw portrait: a sign scene |
| [`scene:draw_beam`](library/scene-draw_beam.webp) | 2 | 127 | 15 | still | draw, sign, signage | draw beam: a sign scene |
| [`scene:draw_frame`](library/scene-draw_frame.webp) | 2 | 145 | 10 | coin, still | draw, sign, signage | draw frame: a sign scene |
| [`scene:chip_flip`](library/scene-chip_flip.webp) | 2 | 120 | 11 | coin, still | chip, sign, signage | chip flip: a sign scene |
| [`scene:chip_door`](library/scene-chip_door.webp) | 2 | 120 | 11 | coin, spin, still | chip, sign, signage | chip door: a sign scene |
| [`scene:chip_forgot`](library/scene-chip_forgot.webp) | 3 | 151 | 7 | coin, grow, still, warp | chip, sign, signage | chip forgot: a sign scene |
| [`scene:chip_exit`](library/scene-chip_exit.webp) | 2 | 145 | 9 | coin, still | chip, sign, signage | chip exit: a sign scene |
| [`scene:chip_last_call`](library/scene-chip_last_call.webp) | 3 | 120 | 13 | coin, still | chip, sign, signage | chip last call: a sign scene |
| [`scene:fireworks_show`](library/scene-fireworks_show.webp) | 5 | 81 | 6 | colour-chase, scroll, step, zoom | festive, fire, reserved | fireworks show: a fire scene |
| [`scene:year_one`](library/scene-year_one.webp) | 4 | 122 | 3 | coin, tumble, warp, zoom | brand, festive, reserved, type | 2027, three ways: gold, with the mark, and the rainbow wave |
| [`scene:last_orders`](library/scene-last_orders.webp) | 2 | 141 | 3 | coin, step, still | brand, time, type | Before midnight only: the old year, turning |
| [`scene:logo_sting`](library/scene-logo_sting.webp) | 3 | 73 | 2 | coin, still | brand, knot | the phase change: a dark beat, the mark traces in, then turns in the phase&#x27;s colours |

### Program picks (`prog:`, 67)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| `prog:animation_a:15` | 5 | — | 1 | still | geometry, peak, pick, vendor | lightning |
| `prog:animation_a:6` | 3 | — | 1 | still | animal, pick, safari, vendor | eagle |
| `prog:animation_a:12` | 3 | — | 1 | still | festive, pick, time, vendor | calendar flip |
| `prog:animation_a:26` | 1 | — | 1 | still | calm, pick, vendor | lotus |
| `prog:animation_a:41` | 3 | — | 1 | still | animal, pick, safari, vendor | snake |
| `prog:animation_b:11` | 4 | — | 1 | still | geometry, haze, peak, pick, vendor | 3D cube (green) |
| `prog:animation_b:12` | 4 | — | 1 | still | geometry, haze, peak, pick, vendor | 3D cube (blue) |
| `prog:animation_a:1` | 2 | — | 1 | still | calm, pick, vendor | world map |
| `prog:animation_a:3` | 2 | — | 1 | still | animal, pick, safari, vendor | flamingo |
| `prog:animation_a:21` | 3 | — | 1 | still | animal, pick, safari, vendor | leaping fish |
| `prog:animation_a:22` | 3 | — | 1 | still | animal, pick, safari, vendor | lizard |
| `prog:animation_a:32` | 2 | — | 1 | still | animal, pick, safari, vendor | whale |
| `prog:animation_a:33` | 4 | — | 1 | still | animal, pick, safari, vendor | kangaroo |
| `prog:animation_a:35` | 2 | — | 1 | still | calm, pick, safari, vendor | palm beach |
| `prog:animation_a:36` | 3 | — | 1 | still | animal, pick, safari, vendor | octopus |
| `prog:animation_a:46` | 5 | — | 1 | still | geometry, haze, peak, pick, vendor | hexagon tunnel |
| `prog:animation_a:34` | 4 | — | 1 | still | animal, safari, vendor | big cat prowling |
| `prog:animation_a:2` | 4 | — | 1 | still | animal, safari, vendor | winged lion |
| `prog:animation_a:7` | 4 | — | 1 | still | animal, safari, vendor | galloping horse |
| `prog:animation_a:5` | 2 | — | 1 | still | animal, safari, vendor | parrot |
| `prog:animation_a:10` | 2 | — | 1 | still | animal, safari, vendor | parrot in flight |
| `prog:animation_a:20` | 3 | — | 1 | still | animal, safari, vendor | bird of prey swooping |
| `prog:animation_a:19` | 3 | — | 1 | still | animal, safari, vendor | bat |
| `prog:animation_a:38` | 3 | — | 1 | still | animal, safari, vendor | bats |
| `prog:animation_a:40` | 2 | — | 1 | still | animal, safari, vendor | ram |
| `prog:animation_a:37` | 2 | — | 1 | still | animal, safari, vendor | dove |
| `prog:animation_b:9` | 3 | — | 1 | still | animal, safari, vendor | giraffe-like grazer |
| `prog:animation_a:27` | 1 | — | 1 | still | calm, safari, vendor | leaves |
| `prog:animation_a:42` | 1 | — | 1 | still | calm, vendor | flowers |
| `prog:animation_a:0` | 2 | — | 1 | still | calm, festive, vendor | sparkle trail |
| `prog:animation_b:10` | 2 | — | 1 | still | calm, festive, vendor | sparkles |
| `prog:animation_a:39` | 4 | — | 1 | spin | festive, geometry, haze, vendor | sunburst ring |
| `prog:animation_a:50` | 3 | — | 1 | still | geometry, haze, vendor | wavy ring |
| `prog:animation_a:23` | 4 | — | 1 | still | festive, peak, vendor | comet |
| `prog:animation_b:2` | 3 | — | 1 | still | party, vendor | dancer |
| `prog:animation_b:3` | 3 | — | 1 | still | party, vendor | dancer (green) |
| `prog:animation_b:8` | 3 | — | 1 | still | party, vendor | dancer with sparks |
| `prog:animation_b:1` | 3 | — | 1 | still | geometry, haze, vendor | building lines |
| `prog:animation_b:13` | 2 | — | 1 | still | calm, vendor | swirl |
| `prog:christmas:76` | 4 | — | 1 | colour-chase | festive, reserved, vendor | Happy New Year (built-in) |
| `prog:christmas:70` | 3 | — | 1 | still | festive, time, vendor | Time Flies (built-in) |
| `prog:christmas:75` | 2 | — | 1 | scan | calm, festive, vendor | balloon |
| `prog:christmas:16` | 1 | — | 1 | spin | calm, vendor | small star |
| `prog:lines:39:spin` | 4 | — | 1 | spin | beam, geometry, haze | 8-ray star, spinning |
| `prog:lines:40:spin` | 4 | — | 1 | colour-chase, spin | beam, geometry, haze | pinwheel, spinning |
| `prog:lines:25:drift` | 3 | — | 1 | colour-chase, scan | beam, haze | 5-ray fan, drifting |
| `prog:lines:21:flip` | 3 | — | 1 | flip | beam, haze | 3-ray fan, coin flip |
| `prog:lines:33:tumble` | 3 | — | 1 | colour-chase, flip | beam, geometry, haze | 4-point star, tumbling |
| `prog:lines:18:sweep` | 3 | — | 1 | scan | beam, haze | bar row, sweeping |
| `prog:lines:45:spin` | 4 | — | 1 | spin | beam, geometry, haze | bow tie, fast spin |
| `prog:lines:23:spin` | 4 | — | 1 | colour-chase, spin | beam, haze | X beams, spinning |
| `prog:lines:38:pulse` | 5 | — | 1 | colour-chase, zoom | geometry, haze, peak | 12-point star, pulsing |
| `prog:lines:31:warp` | 4 | — | 1 | spin, warp | beam, geometry, haze | star blades, warped |
| `prog:arcs:19:spin` | 3 | — | 1 | spin | geometry, haze | spiral, spinning |
| `prog:arcs:33:pulse` | 4 | — | 1 | colour-chase, zoom | geometry, haze, peak | sawtooth ring, pulsing |
| `prog:arcs:41:spin` | 3 | — | 1 | spin | beam, haze | tornado |
| `prog:arcs:36:draw` | 4 | — | 1 | colour-chase, draw-on | geometry, haze | starburst, drawing on |
| `prog:arcs:45:turn` | 2 | — | 1 | spin | calm, geometry | flower petals, slow turn |
| `prog:arcs:46:spin` | 3 | — | 1 | spin | geometry, haze | rainbow petals, spinning |
| `prog:arcs:32:spin` | 3 | — | 1 | spin | geometry, haze | swirl arms, spinning |
| `prog:arcs:0:wave` | 2 | — | 1 | warp | beam, calm, haze | ring, slow wave |
| `prog:bright_dots:18:spin` | 3 | — | 1 | colour-chase, spin | beam, haze | dashed ring, spinning |
| `prog:bright_dots:16:flip` | 3 | — | 1 | colour-chase, flip | geometry, haze | hexagon, coin flip |
| `prog:arcs:0:orbit` | 3 | — | 1 | scan | beam, geometry, haze | ring orbiting in 3D (crescents) |
| `prog:arcs:19:drawspin` | 2 | — | 1 | draw-on, spin | calm, geometry, haze | spiral drawing itself while spinning |
| `prog:arcs:46:bloom` | 4 | — | 1 | colour-chase, spin, zoom | geometry, peak | rainbow flower spinning, pulsing, colour-cycling |
| `prog:lines:38:tumble3d` | 4 | — | 1 | flip | geometry, haze, peak | star tumbling in 3D |

<!-- catalogue:end -->
