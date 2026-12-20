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

696 looks. `—` under points means the look is all Program lists (the projector's own graphics, stepped and moved by the projector); under preview, that the public gallery shows no picture of it.

### Pictograms (`icon:`, 256)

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
| [`icon:cherry`](library/icon-cherry.webp) | 2 | 39 | 4 | pulse, warp | beat-locked, calm, cherry, festive, party, picture, sting | a cherry pair swinging on its stalks: left, down, right, down; it sways and breathes |
| [`icon:cherry_heart`](library/icon-cherry_heart.webp) | 2 | 28 | 3 | pulse | beat-locked, calm, cherry, festive, love, party, picture, sting | a cherry on its stalk drops, squashes on the floor and comes back as a heart; it beats |
| [`icon:atom`](library/icon-atom.webp) | 4 | 55 | 5 | spin | beat-locked, colour-able, hype, party, picture, science, sting | an atom built up a step at a time: one orbit, two, three, electrons flung on, then the orbits round a heart; spins |
| [`icon:rings`](library/icon-rings.webp) | 2 | 37 | 2 | coin | beat-locked, colour-able, love, picture, story, wedding | two wedding rings linked, then a stone that glints; turns like a coin |
| [`icon:lips`](library/icon-lips.webp) | 2 | 22 | 2 | warp | beat-locked, colour-able, love, picture, story | lips, then puckered with a little heart floating up |
| [`icon:mask`](library/icon-mask.webp) | 2 | 35 | 2 | coin | beat-locked, colour-able, picture, story, theatre | a theatre mask smiling, then frowning; turns like a coin |
| [`icon:praying`](library/icon-praying.webp) | 2 | 29 | 2 | pulse, warp | beat-locked, calm, colour-able, faith, picture, story | two hands pressed together in prayer, then light going up off them |
| [`icon:shooting_star`](library/icon-shooting_star.webp) | 3 | 39 | 5 | warp | beat-locked, colour-able, fall, night, picture, sky, star, wish | a star falling out of the sky: high, falling with a long trail, landed in sparks, a shower of three, rising back up; a sway |
| [`icon:boomerang`](library/icon-boomerang.webp) | 3 | 18 | 3 | spin | back, beat-locked, colour-able, picture, return, sport, throw | a boomerang thrown, turning at the far end, back again; it spins |
| [`icon:magnifier`](library/icon-magnifier.webp) | 2 | 23 | 2 | warp | beat-locked, check, colour-able, detective, look, picture, search | a magnifying glass searching, then a tick in its lens; a sway |
| [`icon:cruise_ship`](library/icon-cruise_ship.webp) | 2 | 37 | 2 | warp | beat-locked, boat, colour-able, holiday, picture, sea, travel | a cruise liner sailing, then smoking on a swell; it rides a warp |
| [`icon:baseball`](library/icon-baseball.webp) | 3 | 26 | 2 | warp | ball, beat-locked, catch, colour-able, game, picture, sport | a bat swinging at the ball, then the ball caught in a mitt; a sway |
| [`icon:mortarboard`](library/icon-mortarboard.webp) | 2 | 23 | 2 | coin | beat-locked, celebrate, colour-able, graduate, picture, school, study | a graduation cap, then thrown up turning; turn it like a coin |
| [`icon:breaker`](library/icon-breaker.webp) | 3 | 20 | 3 | warp | beat-locked, colour-able, nature, picture, story, water | an ocean wave: a swell rising, curling over, crashing in spray; ride it on a warp |
| [`icon:bonfire`](library/icon-bonfire.webp) | 3 | 36 | 3 | warp | beat-locked, colour-able, fire, party, picture, sting, story | a fire on crossed logs: low, tall and leaning, the other way with sparks |
| [`icon:spirit`](library/icon-spirit.webp) | 2 | 23 | 3 | scroll, warp | beat-locked, calm, colour-able, picture, spirit, story | a spirit rising, a wisp for a body: arms down, out, up; drift it up the wall |
| [`icon:hand_drum`](library/icon-hand_drum.webp) | 4 | 45 | 2 | warp | beat, beat-locked, colour-able, music, party, picture, sting | a hand drum and a hand: raised, then striking the skin, which rings |
| [`icon:flag_diamond`](library/icon-flag_diamond.webp) | 3 | 31 | 3 | spin | beat-locked, colour-able, geometry, party, picture, sting, travel | a diamond on its side, then a globe inside it, then a band of stars across the globe; spin it |
| [`icon:sugarloaf`](library/icon-sugarloaf.webp) | 1 | 26 | 2 | warp | beat-locked, calm, colour-able, picture, story, travel | a sugarloaf mountain over a bay, a cable car climbing the wire to its top |
| [`icon:toucan`](library/icon-toucan.webp) | 2 | 39 | 2 | coin | animal, beat-locked, colour-able, picture, story | a toucan on a branch, beak shut, then open and calling; turn it like a coin |
| [`icon:football`](library/icon-football.webp) | 3 | 39 | 3 | spin | beat-locked, colour-able, party, picture, sport, sting | a football spinning (the panels turn a fifth a step), then kicked, flying with speed lines |
| [`icon:samba_dancer`](library/icon-samba_dancer.webp) | 4 | 40 | 2 | warp | beat-locked, colour-able, dance, party, picture, sting, story | a carnival dancer in a headdress of feathers: arms up, then hips swung out |
| [`icon:record`](library/icon-record.webp) | 3 | 51 | 5 | spin | beat-locked, colour-able, dj, music, party, picture, sting | a vinyl record with a label: the arm drops on, it turns, an arrow runs round it backwards (the rewind), the arm lifts off; spins |
| [`icon:decks`](library/icon-decks.webp) | 3 | 54 | 3 | coin | beat-locked, colour-able, dj, music, party, picture, sting | a pair of DJ decks and a mixer, the faders moving each step; turns like a coin |
| [`icon:head_nod`](library/icon-head_nod.webp) | 3 | 31 | 4 | flip | beat-locked, colour-able, dance, music, party, picture, sting | a head nodding to the beat: upright, thrown forward, thrown back, snapped right down; tumbles forward on the projector&#x27;s own axis |
| [`icon:footsteps`](library/icon-footsteps.webp) | 3 | 32 | 4 | scroll | beat-locked, colour-able, dance, party, picture, sting | two footprints doing the two-step: left, right, a side step, a kick; step them across the wall |
| [`icon:headphones`](library/icon-headphones.webp) | 2 | 39 | 2 | warp | beat-locked, colour-able, dj, music, picture | a pair of DJ headphones, then sound coming out of both cups |
| [`icon:warning`](library/icon-warning.webp) | 2 | 15 | 2 | warp | beat-locked, colour-able, danger, picture, story | a warning triangle with an exclamation mark, then flashing |
| [`icon:smartphone`](library/icon-smartphone.webp) | 2 | 31 | 3 | pulse, warp | beat-locked, colour-able, picture, story, tech | a phone: dark, ringing, then struck through (silent) |
| [`icon:wristwatch`](library/icon-wristwatch.webp) | 2 | 26 | 4 | coin | beat-locked, colour-able, luxury, picture, time | a wristwatch whose minute hand jumps a quarter round each step; turns like a coin |
| [`icon:gem`](library/icon-gem.webp) | 3 | 24 | 2 | pulse, spin | beat-locked, colour-able, luxury, party, picture, sting | a cut diamond, then glinting; spins |
| [`icon:champagne`](library/icon-champagne.webp) | 4 | 24 | 2 | warp | beat-locked, celebrate, colour-able, party, picture, sting | a champagne bottle, then tipped with the cork flying off in a spray |
| [`icon:clover`](library/icon-clover.webp) | 2 | 48 | 2 | pulse, spin | beat-locked, colour-able, luck, nature, picture | a four-leaf clover of little hearts, turning |
| [`icon:race_car`](library/icon-race_car.webp) | 4 | 44 | 2 | scroll, warp | beat-locked, colour-able, picture, speed, sport | a racing car from the side, then flat out with speed lines; drive it across |
| [`icon:cash`](library/icon-cash.webp) | 3 | 24 | 2 | warp | beat-locked, colour-able, luxury, money, picture | a stack of banknotes, then fanned out |
| [`icon:scales`](library/icon-scales.webp) | 2 | 22 | 2 | pulse, warp | beat-locked, colour-able, picture, story | the scales of justice, level then tipped |
| [`icon:gamepad`](library/icon-gamepad.webp) | 3 | 31 | 2 | warp | beat-locked, colour-able, fun, game, picture | a game controller, then its buttons going off; shaken |
| [`icon:airliner`](library/icon-airliner.webp) | 3 | 17 | 2 | scroll, warp | beat-locked, colour-able, picture, story, travel | a jet airliner, level, then climbing away; fly it across |
| [`icon:cocktail`](library/icon-cocktail.webp) | 3 | 28 | 4 | warp | beat-locked, colour-able, drink, party, picture, sting, story | a cocktail glass: full with an umbrella, half drunk, tipped over spilling, empty |
| [`icon:television`](library/icon-television.webp) | 2 | 41 | 4 | warp | beat-locked, calm, colour-able, home, picture, story | an old television: lines glowing, snow, a heart on the screen, switched off |
| [`icon:shirt`](library/icon-shirt.webp) | 2 | 27 | 2 | warp | beat-locked, calm, clothes, colour-able, picture, story | a shirt laid flat, then on a hanger, swinging |
| [`icon:pint`](library/icon-pint.webp) | 3 | 26 | 2 | warp | beat-locked, colour-able, drink, party, picture, sting | a pint of beer with a head of foam, then raised and tipped, the foam slopping over |
| [`icon:hand_mirror`](library/icon-hand_mirror.webp) | 2 | 31 | 2 | coin | beat-locked, calm, colour-able, picture, self, story | a hand mirror, then a glint across it; turns like a coin |
| [`icon:digital_clock`](library/icon-digital_clock.webp) | 3 | 30 | 4 | spin | beat-locked, colour-able, geometry, party, picture, sting, time | a digital clock: 09:00, 17:00, 00:00, 06:00; spin it |
| [`icon:alarm_clock`](library/icon-alarm_clock.webp) | 3 | 44 | 2 | warp | beat-locked, colour-able, picture, story, time | a twin-bell alarm clock, quiet, then ringing and shaking; a hard warp |
| [`icon:turbine`](library/icon-turbine.webp) | 4 | 42 | 2 | spin | beat-locked, colour-able, geometry, machine, picture | a turbine wheel, its blades a sixth further round each step; spin it fast |
| [`icon:microphone`](library/icon-microphone.webp) | 3 | 33 | 2 | warp | beat-locked, colour-able, music, party, picture, sting, story | a microphone on its stand, then tipped to the singer with rings of sound |
| [`icon:lightbulb`](library/icon-lightbulb.webp) | 2 | 38 | 2 | pulse | beat-locked, calm, colour-able, picture, story | a light bulb, off, then on with rays: an idea; a pulse |
| [`icon:bed`](library/icon-bed.webp) | 1 | 31 | 3 | warp | beat-locked, calm, colour-able, night, picture, story | a bed: someone asleep under the blanket, sat bolt upright, then the bed empty |
| [`icon:snooze`](library/icon-snooze.webp) | 1 | 12 | 3 | scroll, warp | beat-locked, calm, colour-able, night, picture | sleep: one Z, two, three, rising and growing; drift it up the wall |
| [`icon:cloud`](library/icon-cloud.webp) | 1 | 32 | 2 | scroll, warp | beat-locked, calm, colour-able, picture, weather | a cloud, then light falling from under it; drift it across |
| [`icon:anchor`](library/icon-anchor.webp) | 2 | 23 | 2 | scroll, warp | beat-locked, colour-able, picture, story, water | an anchor sinking, then swung over on its chain; drop it down the wall |
| [`icon:air_bubbles`](library/icon-air_bubbles.webp) | 2 | 40 | 3 | warp | beat-locked, calm, colour-able, picture, water | bubbles of air rising, a little higher each step: under water |
| [`icon:wings`](library/icon-wings.webp) | 2 | 47 | 2 | warp | beat-locked, colour-able, love, picture, story | a pair of wings under a halo, raised then beating down |
| [`icon:peek`](library/icon-peek.webp) | 2 | 30 | 3 | warp | beat-locked, colour-able, picture, playful, story | peekaboo: eyes peeking over a ledge, looking one way, the other, then ducked down |
| [`icon:surfer`](library/icon-surfer.webp) | 3 | 35 | 2 | warp | beat-locked, colour-able, picture, sport, story, water | a surfer riding a curling wave: up on the crest, then carving down the face |
| [`icon:swimmer`](library/icon-swimmer.webp) | 2 | 42 | 2 | spin | beat-locked, colour-able, picture, story, water | a swimmer diving into deep water, then deep down in a trail of bubbles; turn it slowly |
| [`icon:road`](library/icon-road.webp) | 3 | 27 | 3 | warp | beat-locked, colour-able, picture, speed, story, travel | a road running to the horizon: the centre dashes rush at you, then a runner up the middle |
| [`icon:handshake`](library/icon-handshake.webp) | 2 | 29 | 2 | warp | beat-locked, colour-able, deal, friends, picture, story | two hands reaching for each other, then clasped: a deal, a friend |
| [`icon:boxing_ring`](library/icon-boxing_ring.webp) | 3 | 22 | 2 | warp | beat-locked, colour-able, fight, picture, sport, story | a boxing ring: the ropes taut, then bowed in the middle (thrown on the ropes) |
| [`icon:jacket`](library/icon-jacket.webp) | 2 | 37 | 2 | warp | beat-locked, clothes, cold, colour-able, picture, story | a zip-up jacket, then the collar up and cold air puffing out |
| [`icon:snowflake`](library/icon-snowflake.webp) | 2 | 30 | 2 | pulse, spin | beat-locked, calm, cold, colour-able, picture, weather | a snowflake, then turned and grown: it twinkles; spin it slowly |
| [`icon:ear`](library/icon-ear.webp) | 2 | 36 | 2 | warp | beat-locked, calm, colour-able, music, picture, story | an ear, then sound coming in to it in three arcs: listening, hearing it all |
| [`icon:couture_window`](library/icon-couture_window.webp) | 5 | 48 | 5 | warp | bag, beat-locked, colour-able, fashion, picture | a handbag on a shop plinth |
| [`icon:kick_drum`](library/icon-kick_drum.webp) | 4 | 45 | 4 | zoom | beat, beat-locked, colour-able, music, party, picture, sting | a kick drum from the front, its skin clear for a mark: struck and ringing, sticks laid on it, throwing rings of sound; pumps |
| [`icon:drum_kit`](library/icon-drum_kit.webp) | 3 | 56 | 3 | coin | beat, beat-locked, colour-able, music, party, picture, sting | a drum kit, kick, snare, tom, hi-hat and crash: the snare and crash hit, then the hats closed and the tom; turns like a coin |
| [`icon:drumsticks`](library/icon-drumsticks.webp) | 3 | 20 | 4 | spin | beat, beat-locked, colour-able, music, party, picture, sting | a pair of drumsticks: crossed, raised, striking with marks, a roll; spins |
| [`icon:splashed_tee`](library/icon-splashed_tee.webp) | 3 | 28 | 2 | warp | beat-locked, clothing, colour-able, picture, street | a splash on a short sleeve top |
| [`icon:home_switch`](library/icon-home_switch.webp) | 3 | 31 | 4 | coin | architecture, beat-locked, colour-able, picture, transport | a little house crossed by switching rails |
| [`icon:globe`](library/icon-globe.webp) | 3 | 49 | 4 | coin | beat-locked, colour-able, geometry, party, picture, sting, travel | a globe turning a twelfth a step; then a pin on it, a flight path round it, a heart pinned to it; turn it like a coin |
| [`icon:clock_tower`](library/icon-clock_tower.webp) | 2 | 44 | 2 | warp | beat-locked, city, colour-able, picture, time, travel | Big Ben&#x27;s clock tower, then its bells ringing out either side; a warp |
| [`icon:eiffel_tower`](library/icon-eiffel_tower.webp) | 2 | 38 | 2 | coin | beat-locked, city, colour-able, picture, travel | the Eiffel Tower, then sparkling with lights; turn it like a coin |
| [`icon:leaning_tower`](library/icon-leaning_tower.webp) | 2 | 31 | 2 | warp | beat-locked, city, colour-able, picture, travel | the leaning tower of Pisa, then leaning further with a hand holding it up; a warp |
| [`icon:temple`](library/icon-temple.webp) | 2 | 33 | 2 | warp | beat-locked, calm, city, colour-able, picture, travel | a Greek temple of five columns, then the sun coming up behind it; a warp |
| [`icon:house`](library/icon-house.webp) | 2 | 25 | 2 | pulse | beat-locked, calm, colour-able, home, picture, story | a house, then lit: a heart in the window, smoke from the chimney; home; a pulse |
| [`icon:ballerina`](library/icon-ballerina.webp) | 3 | 32 | 2 | coin | beat-locked, colour-able, dance, party, picture, sting, story | a ballerina en pointe, then in an arabesque; turn her like a coin |
| [`icon:exposure_iris`](library/icon-exposure_iris.webp) | 3 | 34 | 5 | warp | beat-locked, colour-able, picture | a six-blade optical shutter |
| [`icon:exposure_camera`](library/icon-exposure_camera.webp) | 3 | 38 | 3 | warp | beat-locked, colour-able, picture | a camera with a lens and a side flash |
| [`icon:exposure_coupe`](library/icon-exposure_coupe.webp) | 3 | 27 | 3 | warp | beat-locked, colour-able, picture | a low car with its lamps on |
| [`icon:exposure_portrait`](library/icon-exposure_portrait.webp) | 3 | 24 | 2 | warp | beat-locked, colour-able, picture | a framed figure in a gallery |
| [`icon:exposure_cabin`](library/icon-exposure_cabin.webp) | 3 | 28 | 3 | warp | beat-locked, colour-able, picture | a seat beside an aircraft window |
| [`icon:pressure_gauge`](library/icon-pressure_gauge.webp) | 3 | 46 | 4 | coin | beat-locked, circle, colour-able, machine, picture | a sweeping pressure gauge |
| [`icon:ghost_town_open_gable`](library/icon-ghost_town_open_gable.webp) | 3 | 16 | 5 | coin | beat-locked, colour-able, flight, house, morph, picture | the gable splits into two wings |
| [`icon:ghost_town_offset_guitar`](library/icon-ghost_town_offset_guitar.webp) | 4 | 25 | 3 | warp | beat-locked, colour-able, instrument, music, picture | the neck tilts with the strum |
| [`icon:ghost_town_celestial_crown`](library/icon-ghost_town_celestial_crown.webp) | 2 | 15 | 3 | coin | beat-locked, colour-able, crown, picture, star | the star lifts above the crown |
| [`icon:film_splice`](library/icon-film_splice.webp) | 3 | 66 | 4 | coin, warp | beat-locked, colour-able, geometry, music, picture | two perforated film strips and a shifting diagonal splice |
| [`icon:infinity`](library/icon-infinity.webp) | 2 | 38 | 4 | warp | beat-locked, calm, colour-able, love, picture, story, time | the sign for infinity: half drawn, whole, doubled, then arrows running round it |
| [`icon:crossroads`](library/icon-crossroads.webp) | 2 | 28 | 3 | warp | beat-locked, choice, colour-able, picture, story, travel | a road forking in two: both ways open, a figure at the fork, the chosen way to infinity |
| [`icon:dice`](library/icon-dice.webp) | 3 | 42 | 2 | tumble | beat-locked, chance, colour-able, party, picture, sting, story | two dice at rest, then tumbling: chance, fate; tumble them on both axes |
| [`icon:sprout`](library/icon-sprout.webp) | 1 | 49 | 3 | warp | beat-locked, calm, colour-able, life, nature, picture, story | a seed in the ground, a shoot with two leaves, a flower open: life growing |
| [`icon:speedometer`](library/icon-speedometer.webp) | 4 | 39 | 3 | warp | beat-locked, colour-able, picture, speed, story, travel | a speedometer: the needle low, half way, hard into the red (full throttle) |
| [`icon:headlines_front_page`](library/icon-headlines_front_page.webp) | 3 | 29 | 2 | spin | beat-locked, colour-able, media, paper, picture, story | a newspaper with a turning corner |
| [`icon:survey_balloon`](library/icon-survey_balloon.webp) | 3 | 34 | 4 | scroll, warp | beat-locked, colour-able, geometry, picture, transport | survey balloon fills and its tether changes direction |
| [`icon:flame`](library/icon-flame.webp) | 3 | 32 | 4 | warp | beat-locked, colour-able, fire, heat, party, picture, sting, story | one flame with its hot heart: kindled, tall and licking out, leaning the other way with sparks, a blaze of three tongues; flickers on a warp |
| [`icon:chili`](library/icon-chili.webp) | 2 | 36 | 3 | warp | beat-locked, colour-able, food, heat, party, picture, sting | a chilli pepper: whole, steaming, on fire; sways |
| [`icon:steel_pan`](library/icon-steel_pan.webp) | 3 | 59 | 2 | warp | beat, beat-locked, caribbean, colour-able, music, party, picture, sting | a steel pan with its dented notes: the sticks laid on it, then striking with the notes ringing; turn it like a coin |
| [`icon:torch`](library/icon-torch.webp) | 3 | 34 | 4 | coin | beat-locked, colour-able, fire, party, picture, sting, story | a torch held up: a small flame, tall, tipped as it is handed on, blazing with sparks; turn it like a coin |
| [`icon:storm_cloud`](library/icon-storm_cloud.webp) | 3 | 34 | 3 | warp | beat-locked, colour-able, picture, story, weather | a storm cloud: rain, a bolt of lightning, then the sun breaking out behind it; a warp |
| [`icon:skeleton`](library/icon-skeleton.webp) | 3 | 43 | 2 | coin | beat-locked, colour-able, dance, halloween, picture, story | a skeleton standing, then dancing (an arm up, a knee lifted); turn it like a coin |
| [`icon:mountain_climber`](library/icon-mountain_climber.webp) | 3 | 29 | 2 | warp | beat-locked, colour-able, journey, picture, story | a climber half way up a mountain, then on the summit with a flag; a warp |
| [`icon:parent_and_child`](library/icon-parent_and_child.webp) | 2 | 43 | 3 | coin | beat-locked, calm, colour-able, family, picture, story | a parent and child hand in hand, the child walking on alone, then grown and holding a torch up high; turn it like a coin |
| [`icon:open_book`](library/icon-open_book.webp) | 1 | 32 | 4 | warp | beat-locked, calm, colour-able, picture, story, time | an old book: shut, open with writing, a page turning, light rising out of it |
| [`icon:hero_crest`](library/icon-hero_crest.webp) | 3 | 38 | 4 | coin | beat-locked, colour-able, hero, love, picture, story | a hero&#x27;s shield: empty, a star on it, a heart on it, the heart with wings; turn it like a coin |
| [`icon:greek_helmet`](library/icon-greek_helmet.webp) | 2 | 33 | 2 | warp | beat-locked, colour-able, hero, history, picture, story | a crested Greek helmet side on, then its plume blown back and a glint |
| [`icon:spider_web`](library/icon-spider_web.webp) | 2 | 43 | 2 | warp | beat-locked, colour-able, hero, nature, picture, story | a spider&#x27;s web, then a spider dropping on its thread; turn it slowly |
| [`icon:bat_flight`](library/icon-bat_flight.webp) | 3 | 28 | 2 | pulse, warp | animal, beat-locked, colour-able, hero, night, picture | a bat, wings up then beating down |
| [`icon:gift_box`](library/icon-gift_box.webp) | 2 | 25 | 2 | warp | beat-locked, colour-able, festive, love, party, picture, sting | a present tied with a bow, then the lid lifted and light coming out |
| [`icon:caped_hero`](library/icon-caped_hero.webp) | 3 | 25 | 3 | warp | beat-locked, colour-able, hero, picture, story, travel | a hero in a cape standing, flying flat out, then an ordinary person with the cape dropped |
| [`icon:fairy_castle`](library/icon-fairy_castle.webp) | 2 | 49 | 2 | warp | beat-locked, calm, colour-able, love, picture, story | a fairy-tale castle with two towers; the flag flies and a star comes out |
| [`icon:stone_tablets`](library/icon-stone_tablets.webp) | 1 | 40 | 2 | warp | beat-locked, calm, colour-able, history, picture, story | two stone tablets with writing, then glowing |
| [`icon:eclipse`](library/icon-eclipse.webp) | 3 | 35 | 3 | warp | beat-locked, colour-able, night, picture, sky, story, time | the sun, the moon half over it, the total eclipse in a ring of fire |
| [`icon:loose_knot`](library/icon-loose_knot.webp) | 3 | 39 | 4 | warp | beat-locked, colour-able, freedom, party, picture, rope, sting, story | a rope knot coming loose: pulled tight, loosening, a loose open loop, untied and flying free; sways on a warp |
| [`icon:confetti`](library/icon-confetti.webp) | 3 | 51 | 3 | warp | beat-locked, celebration, colour-able, party, picture, sting | a party popper bursting, confetti falling with streamers, then settled on the floor; drifts on a warp |
| [`icon:balloon`](library/icon-balloon.webp) | 2 | 54 | 3 | warp | beat-locked, celebration, colour-able, freedom, party, picture, sting | a balloon tied on its string, let go and rising, then three balloons floating away |
| [`icon:envelope`](library/icon-envelope.webp) | 2 | 34 | 5 | coin | beat-locked, colour-able, love, picture, story | a letter: shut, the flap open, sliding out, written, sealed with a heart |
| [`icon:paper_plane`](library/icon-paper_plane.webp) | 3 | 15 | 2 | scroll, warp | beat-locked, colour-able, party, picture, playful, sting | a paper plane gliding across; banks up with speed lines |
| [`icon:teardrop`](library/icon-teardrop.webp) | 1 | 19 | 2 | scroll, warp | beat-locked, calm, colour-able, dark, picture | a tear, then the tear falling and splashing |
| [`icon:suitcase`](library/icon-suitcase.webp) | 2 | 13 | 2 | warp | beat-locked, colour-able, picture, place, story | a suitcase standing, then picked up and swinging |
| [`icon:candle`](library/icon-candle.webp) | 1 | 11 | 2 | warp | beat-locked, calm, colour-able, dark, festive, picture | a candle whose flame leans one way and the other; flickers on a warp |
| [`icon:battery`](library/icon-battery.webp) | 3 | 29 | 6 | pulse, warp | beat-locked, colour-able, party, picture, sting, story, time | full, three cells, two, one (low), empty, then charging with a bolt |
| [`icon:hourglass`](library/icon-hourglass.webp) | 2 | 22 | 4 | coin | beat-locked, colour-able, picture, story, time | the sand runs from the top to the bottom until it has run out; turns like a coin |
| [`icon:wall_clock`](library/icon-wall_clock.webp) | 3 | 28 | 4 | pulse, warp | beat-locked, colour-able, count, party, picture, sting, time | the minute hand jumps a quarter round each step, to a minute to twelve |
| [`icon:polaroid`](library/icon-polaroid.webp) | 2 | 54 | 4 | pulse, warp | beat-locked, colour-able, love, picture, story | an instant photo develops, then three fan out, then one falls away |
| [`icon:sunset`](library/icon-sunset.webp) | 2 | 22 | 4 | pulse, warp | beat-locked, calm, colour-able, picture, place, story | the sun sinks below the horizon a step at a time, then two stars come out |
| [`icon:bicycle`](library/icon-bicycle.webp) | 3 | 42 | 3 | warp | beat-locked, colour-able, free, journey, picture, story | a bicycle and its rider: riding along, the front wheel lifting off, then airborne and climbing; a warp |
| [`icon:ponytail`](library/icon-ponytail.webp) | 2 | 37 | 2 | warp | beat-locked, calm, colour-able, face, picture, story | a face with its hair tied up in a ponytail: smiling, then tipped and winking; a warp |
| [`icon:leaf`](library/icon-leaf.webp) | 2 | 23 | 2 | scroll, warp | beat-locked, calm, colour-able, nature, picture, seasons | a leaf on its stalk, then falling, turned over in the air; drift it across |
| [`icon:thermometer`](library/icon-thermometer.webp) | 2 | 33 | 4 | pulse, warp | beat-locked, colour-able, picture, story, weather | the mercury climbs a step at a time and boils over |
| [`icon:pastry`](library/icon-pastry.webp) | 2 | 35 | 2 | coin | beat-locked, colour-able, food, party, picture, sting | a half-moon pastry with a crimped edge; then hot, steaming; turns like a coin |
| [`icon:mirage`](library/icon-mirage.webp) | 2 | 49 | 4 | warp | beat-locked, calm, colour-able, desert, picture, sun | the sun on a desert horizon, rising a step at a time, heat shimmering under it on a warp |
| [`icon:coin`](library/icon-coin.webp) | 3 | 24 | 2 | coin | beat-locked, colour-able, money, party, picture, sting | a coin face on, then edge-on: it spins |
| [`icon:palm`](library/icon-palm.webp) | 1 | 20 | 2 | warp | beat-locked, calm, colour-able, desert, picture | a palm tree, fronds swaying one way then the other |
| [`icon:megaphone`](library/icon-megaphone.webp) | 4 | 21 | 2 | pulse, warp | beat-locked, colour-able, hype, party, picture, sting | a megaphone; then its sound going out in arcs |
| [`icon:handbag`](library/icon-handbag.webp) | 2 | 14 | 2 | warp | beat-locked, colour-able, fashion, picture | a handbag, still, then swung |
| [`icon:singer`](library/icon-singer.webp) | 2 | 39 | 2 | warp | beat-locked, colour-able, music, party, person, picture, sting | a woman in a long dress singing into a hand-held microphone; then an arm up and her voice going out |
| [`icon:sound_system`](library/icon-sound_system.webp) | 4 | 46 | 3 | pulse | bass, beat-locked, colour-able, music, party, picture, sting | a stack of speaker boxes, silent; the cones pumping; the wall of sound (pulse it on the bass) |
| [`icon:lion`](library/icon-lion.webp) | 3 | 46 | 2 | warp | animal, beat-locked, colour-able, jungle, picture, safari | a lion&#x27;s head in its mane, calm, then roaring with the mane flared |
| [`icon:chrome_blade`](library/icon-chrome_blade.webp) | 4 | 28 | 4 | coin, warp | beat-locked, chrome, colour-able, geometry, picture | a folding chrome blade |
| [`icon:theatre_marquee`](library/icon-theatre_marquee.webp) | 3 | 45 | 4 | warp | beat-locked, city, colour-able, party, picture, sting | stepped cinema sign with chasing bulbs |
| [`icon:lowrider`](library/icon-lowrider.webp) | 4 | 45 | 4 | warp | beat-locked, car, colour-able, party, picture, sting | a coupé lifting on hydraulic suspension |
| [`icon:steam_locomotive`](library/icon-steam_locomotive.webp) | 3 | 48 | 4 | warp | beat-locked, colour-able, picture, travel | a steam engine working its connecting rod |
| [`icon:basketball`](library/icon-basketball.webp) | 3 | 31 | 3 | spin | beat-locked, colour-able, picture, sport | a basketball spinning in the air |
| [`icon:constellation`](library/icon-constellation.webp) | 2 | 40 | 3 | tilt, warp | beat-locked, colour-able, love, night, picture, space, stars | stars in the night: loose, then joined into a heart, then the heart with a shooting star; turn it slowly |
| [`icon:jigsaw_heart`](library/icon-jigsaw_heart.webp) | 2 | 34 | 2 | pulse | beat-locked, colour-able, heart, love, picture | a heart in two jigsaw halves: apart, then together and whole with sparks (completing; a pulse) |
| [`icon:face_profile`](library/icon-face_profile.webp) | 1 | 34 | 3 | warp | beat-locked, calm, colour-able, love, person, picture | a woman&#x27;s face in profile, long hair: calm; hair in the wind, eye wide; a heart in her head |
| [`icon:pressure_dial`](library/icon-pressure_dial.webp) | 4 | 50 | 4 | scroll, warp | beat-locked, colour-able, geometry, picture, transport | pressure gauge with graduated scale and sweeping needle |
| [`icon:hinged_lattice`](library/icon-hinged_lattice.webp) | 4 | 28 | 5 | warp | beat-locked, city, colour-able, geometry, picture | a wire lattice folding along a central seam |
| [`icon:thinking_head`](library/icon-thinking_head.webp) | 2 | 53 | 4 | warp | beat-locked, colour-able, love, people, picture, story, thought | a head in profile: thought bubbles rising, a spiral going round inside, a heart inside, then two heads facing with a heart between; sways on a warp |
| [`icon:dartboard`](library/icon-dartboard.webp) | 3 | 47 | 3 | warp | aim, beat-locked, colour-able, game, party, picture, sting | a dartboard: the dart misses and sticks in the wall, lands in the outer ring, then hits the bullseye; a warp |
| [`icon:heart_arrow`](library/icon-heart_arrow.webp) | 3 | 23 | 2 | warp | beat-locked, colour-able, love, party, picture, sting | cupid&#x27;s arrow flying at a heart, then through it; a warp |
| [`icon:marcher`](library/icon-marcher.webp) | 3 | 36 | 2 | warp | beat, beat-locked, colour-able, free, music, picture, story | a figure marching with a drum at the hip: knee up and sticks raised, then the other knee and the sticks striking; a warp |
| [`icon:key`](library/icon-key.webp) | 2 | 30 | 2 | coin | beat-locked, colour-able, free, home, picture, story | a door key, then tipped and turning with two glints; turn it like a coin |
| [`icon:crown`](library/icon-crown.webp) | 3 | 34 | 2 | pulse, warp | beat-locked, colour-able, party, picture, sting, story, win | a crown with three jewels, then tipped with its jewels glinting; it breathes |
| [`icon:cloud_house`](library/icon-cloud_house.webp) | 2 | 39 | 3 | scroll, warp | beat-locked, colour-able, dream, home, love, picture, sky | a little house on a cloud: alone; a heart in the window, warmth rising; at night with the moon and a star |
| [`icon:shield`](library/icon-shield.webp) | 2 | 25 | 2 | coin | beat-locked, colour-able, hero, picture, safe, strong | a shield with a chevron, then a bullet glancing off it with a spark; turns like a coin |
| [`icon:stairway`](library/icon-stairway.webp) | 2 | 49 | 3 | warp | beat-locked, climb, colour-able, heaven, hope, picture | steps up into a cloud under a halo; a figure halfway up; the figure at the top reaching for it |
| [`icon:no_smoking`](library/icon-no_smoking.webp) | 1 | 35 | 2 | warp | beat-locked, colour-able, party, picture, rule, sign, sting | the no-smoking sign, then its smoke curling up into a little heart |
| [`icon:palm_sunset`](library/icon-palm_sunset.webp) | 2 | 49 | 4 | warp | beach, beat-locked, colour-able, night, picture, summer, sun, travel | a palm on the sea&#x27;s horizon: sunrise, the sun up, sunset on the water, the moon at night; a slow sway |
| [`icon:flamingo`](library/icon-flamingo.webp) | 2 | 29 | 2 | coin | animal, beach, beat-locked, colour-able, picture, summer | a flamingo on one leg, then dipping its head to feed; turn it like a coin |
| [`icon:dinner_plate`](library/icon-dinner_plate.webp) | 1 | 48 | 2 | warp | beat-locked, colour-able, food, home, picture, story | a plate with a fork and knife, barely touched; then pushed away, the fork across it (not hungry) |
| [`icon:motel_sign`](library/icon-motel_sign.webp) | 2 | 25 | 2 | warp | beat-locked, colour-able, neon, night, party, picture, sting, travel | a roadside motel or bar sign on a pole, an arrow of bulbs to the door; the bulbs chase |
| [`icon:flip_cassette`](library/icon-flip_cassette.webp) | 3 | 40 | 4 | coin, warp | beat-locked, colour-able, machine, music, picture | a twin-spool cassette with loose tape |
| [`icon:rain_pool`](library/icon-rain_pool.webp) | 3 | 52 | 5 | warp | beat-locked, colour-able, picture, rain, water, weather | a drop lands, sends out overlapping ripples, then clears |
| [`icon:carriage`](library/icon-carriage.webp) | 2 | 36 | 2 | warp | beat-locked, colour-able, picture, transport, wedding | a coach riding on two wheels |
| [`icon:watch_ripple`](library/icon-watch_ripple.webp) | 2 | 36 | 2 | warp | beat-locked, colour-able, picture, time, watch | a wristwatch with vibration lines |
| [`icon:road_interchange`](library/icon-road_interchange.webp) | 4 | 26 | 4 | warp | beat-locked, colour-able, geometry, haze, picture, road | a road splitting under flyover chevrons |
| [`icon:staggered_chevrons`](library/icon-staggered_chevrons.webp) | 4 | 24 | 4 | scroll | beat-locked, colour-able, geometry, picture, rhythm, transport | one chevron into four unequal double-time lanes |
| [`icon:marionette`](library/icon-marionette.webp) | 3 | 28 | 2 | warp | beat-locked, colour-able, control, dance, picture, story | a puppet on strings under its control: hanging still, then the control tipped and the puppet pulled into a dance; a warp |
| [`icon:steering_wheel`](library/icon-steering_wheel.webp) | 2 | 36 | 2 | warp | beat-locked, colour-able, control, picture, story, travel | a steering wheel straight ahead, then thrown hard round with marks of the turn; spin it |
| [`icon:embrace`](library/icon-embrace.webp) | 2 | 39 | 2 | warp | beat-locked, colour-able, love, party, picture, sting, story | two people holding each other close, then cheek to cheek and swaying, a little heart rising; turn it like a coin |
| [`icon:smoke_plume`](library/icon-smoke_plume.webp) | 2 | 35 | 4 | warp | beat-locked, colour-able, fire, night, party, picture, smoke, sting | smoke rising: a wisp off an ember, a plume, a billowing cloud, a smoke ring floating up; a slow sway |
| [`icon:crowd`](library/icon-crowd.webp) | 3 | 41 | 3 | warp | beat-locked, colour-able, dance, party, people, picture, sting | a crowd from the back: heads and shoulders, then hands up, then a bolt over them; a warp |
| [`icon:ton_weight`](library/icon-ton_weight.webp) | 3 | 26 | 2 | warp | bass, beat-locked, colour-able, drop, heavy, picture | a heavy ton weight hanging on its rope, then slammed down cracking the floor |
| [`icon:melting`](library/icon-melting.webp) | 2 | 25 | 3 | warp | beat-locked, colour-able, heat, picture, summer, time | an ice cube melting: dripping, half gone, then only a puddle; a warm warp |
| [`icon:no_u_turn`](library/icon-no_u_turn.webp) | 2 | 29 | 2 | coin | beat-locked, choice, colour-able, picture, road, sign, travel | the no-U-turn road sign, then the arrow straight ahead (no going back); turn it like a coin |
| [`icon:tide_buoy`](library/icon-tide_buoy.webp) | 3 | 30 | 4 | coin, warp | beat-locked, colour-able, picture, transport, water | a coast buoy leaning against two wavelets |
| [`icon:sun_calendar`](library/icon-sun_calendar.webp) | 3 | 41 | 4 | coin, warp | beat-locked, colour-able, geometry, picture, time | a calendar page turns through four sun positions |
| [`icon:club_turnstile`](library/icon-club_turnstile.webp) | 3 | 42 | 4 | coin | beat-locked, colour-able, party, people, picture, sting | three clubgoers at a rotating turnstile |
| [`icon:trampoline`](library/icon-trampoline.webp) | 3 | 39 | 4 | warp | beat-locked, colour-able, dream, jump, party, picture, play, sting, story | a figure on a trampoline: crouched as the bed gives, sprung up, flipping over at the top, floating; a sway |
| [`icon:burning_tree`](library/icon-burning_tree.webp) | 3 | 44 | 2 | warp | beat-locked, colour-able, fire, nature, picture, story | a tree with flames licking out of its crown, then tall flames and burning leaves falling; a warp |
| [`icon:ice_cube`](library/icon-ice_cube.webp) | 2 | 25 | 2 | spin, warp | beat-locked, cold, colour-able, drink, picture, story | an ice cube with a glint, then cracked with frost at its foot; turn it slowly |
| [`icon:gold_bar`](library/icon-gold_bar.webp) | 2 | 35 | 2 | coin | beat-locked, colour-able, gold, luxury, money, picture | a bar of gold glinting, then a stack of three; turn it like a coin |
| [`icon:timber_horse`](library/icon-timber_horse.webp) | 3 | 59 | 4 | scroll, warp | animal, beat-locked, colour-able, picture, transport | a timber horse on a rolling cart |
| [`icon:bay_gate`](library/icon-bay_gate.webp) | 3 | 26 | 4 | coin, warp | architecture, beat-locked, colour-able, picture | two diagonal timber gates swing open |
| [`icon:cartwheel`](library/icon-cartwheel.webp) | 4 | 34 | 4 | spin | beat-locked, colour-able, geometry, picture, transport | six wooden spokes in a turning rim |
| [`icon:raster_collapse`](library/icon-raster_collapse.webp) | 4 | 11 | 4 | warp | beat-locked, colour-able, lines, picture, screen | a scan shrinking to a horizontal line |
| [`icon:heart_in_hands`](library/icon-heart_in_hands.webp) | 2 | 65 | 4 | warp | beat-locked, colour-able, gift, heart, love, people, picture | two open hands held out: empty, a heart resting in them, the heart lifted glowing, flying free; a gentle sway |
| [`icon:car_front`](library/icon-car_front.webp) | 3 | 45 | 3 | warp | beat-locked, car, colour-able, night, picture, road, travel | a car head-on out of the night: lamps lit, headlights spreading, full beam; a warp |
| [`icon:padlock`](library/icon-padlock.webp) | 2 | 34 | 4 | coin | beat-locked, choice, colour-able, free, lock, love, picture | a padlock: locked, sprung open, a heart-shaped love lock, the love lock sprung open; turn it like a coin |
| [`icon:ghost`](library/icon-ghost.webp) | 3 | 44 | 4 | warp | beat-locked, colour-able, gone, night, party, picture, spooky, sting, story | a sheet ghost floating: whole, saying boo with its arms up, fading to dashes, then gone but for its eyes; a sway |
| [`icon:poof`](library/icon-poof.webp) | 3 | 30 | 2 | spin, warp | beat-locked, colour-able, gone, magic, picture, smoke, story | a puff of smoke as something vanishes, then three little puffs drifting apart; turn it slowly |
| [`icon:telephone`](library/icon-telephone.webp) | 2 | 33 | 5 | warp | beat-locked, colour-able, love, picture, story, tech | a desk phone: quiet, ringing, ringing harder, off the hook, picked up |
| [`icon:mirror_ball`](library/icon-mirror_ball.webp) | 4 | 58 | 3 | spin | beat-locked, colour-able, dance, party, picture, sting | a mirror ball on its string whose facets turn a step each time; glints; spins |
| [`icon:voguer`](library/icon-voguer.webp) | 4 | 20 | 4 | warp | beat-locked, colour-able, dance, party, picture, sting, story | a figure voguing: hands framing the face, arms in a diamond, hand on hip, the dip |
| [`icon:moon`](library/icon-moon.webp) | 1 | 30 | 2 | warp | beat-locked, calm, colour-able, dream, night, picture | a crescent moon with two stars that twinkle |
| [`icon:sunglasses`](library/icon-sunglasses.webp) | 3 | 27 | 2 | warp | beat-locked, colour-able, cool, party, picture, sting | sunglasses, then a glint across the lenses |
| [`icon:repeat`](library/icon-repeat.webp) | 3 | 24 | 4 | spin | beat-locked, colour-able, party, picture, sting, time | two arrows chasing each other round a circle (again); spins |
| [`icon:headstone`](library/icon-headstone.webp) | 2 | 30 | 3 | coin | beat-locked, colour-able, night, picture, rest, spooky, story | a headstone on its mound: whole; cracked from the top; burst in two with a bony hand reaching out |
| [`icon:iron_gate`](library/icon-iron_gate.webp) | 2 | 39 | 3 | warp | beat-locked, colour-able, door, entry, night, picture, spooky | a cemetery&#x27;s iron gates with spear tips: shut; flung open; burst off their hinges, light through |
| [`icon:peace_sign`](library/icon-peace_sign.webp) | 2 | 34 | 2 | spin | beat-locked, colour-able, love, party, peace, picture, sign, sting | the peace sign, then glowing with eight short rays; it turns slowly |
| [`icon:crosshair`](library/icon-crosshair.webp) | 2 | 27 | 2 | warp | aim, beat-locked, colour-able, picture, sign, target | a sight&#x27;s crosshair, then struck through (no shots); a warp |
| [`icon:grave_hand`](library/icon-grave_hand.webp) | 3 | 28 | 2 | warp | beat-locked, colour-able, hand, party, picture, rise, spooky, sting | fingertips breaking out of the soil, then the whole bony hand up and waving, clods flying |
| [`icon:choice_doors`](library/icon-choice_doors.webp) | 4 | 25 | 4 | coin, warp | architecture, beat-locked, colour-able, geometry, picture | a left and right door trade the lead before both swing wide |

### Beam patterns (`beam:`, 24)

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
| [`beam:cherry_jackpot`](library/beam-cherry_jackpot.webp) | 4 | 106 | 3 | scroll, still, zoom | cherry, festive, geometry, sting | the slot machine: reels roll, stop on cherry cherry cherry, and it pays out |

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

### Haze looks (`haze:`, 25)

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
| [`haze:cherry_stalks`](library/haze-cherry_stalks.webp) | 2 | 38 | 1 | coin | beam, calm, cherry, festive, haze | two green stalks as sheets of light, a red cone hanging on each, swinging |
| [`haze:cherry_burst`](library/haze-cherry_burst.webp) | 5 | 59 | 1 | grow | beam, cherry, festive, haze, peak | the cherry bomb going off: red and green beams exploding out of a point, again and again |

### Geometry (`geo:`, 41)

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
| [`geo:cherry_twirl`](library/geo-cherry_twirl.webp) | 1 | 49 | 1 | coin | calm, cherry, festive, geometry | a cherry pair hung by its stalks, twirling slowly like fruit on a string |
| [`geo:cherry_blossom`](library/geo-cherry_blossom.webp) | 1 | 135 | 1 | warp | calm, cherry, festive, geometry | a branch in flower with the first cherries on it, petals coming down, a breeze through it |
| [`geo:cherry_bough`](library/geo-cherry_bough.webp) | 2 | 114 | 1 | warp | calm, cherry, festive, geometry | a bough of cherries hanging at three lengths, wind in the orchard |
| [`geo:cherry_tied`](library/geo-cherry_tied.webp) | 2 | 74 | 1 | pulse | brand, calm, cherry, festive, geometry, knot | a cherry pair hanging from the A-Knot, the knot their stalks are tied in; it breathes |
| [`geo:cherry_orbit`](library/geo-cherry_orbit.webp) | 3 | 80 | 1 | coin | brand, cherry, festive, geometry, knot | three cherries orbiting the A-Knot, stalks trailing |
| [`geo:cherry_wheel`](library/geo-cherry_wheel.webp) | 4 | 96 | 1 | spin | cherry, festive, geometry | six cherries on a pinwheel of stalks, turning |
| [`geo:cherry_reels`](library/geo-cherry_reels.webp) | 4 | 106 | 1 | scroll | cherry, festive, geometry | slot-machine reels of cherries rolling upwards and round |

### The reel (`reel:`, 32)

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
| [`reel:cherry_grow`](library/reel-cherry_grow.webp) | 2 | 54 | 5 | still, warp | calm, cherry, festive, sting | a bud flowers, sets green fruit and ripens into a red pair on long stalks |
| [`reel:cherry_drop`](library/reel-cherry_drop.webp) | 3 | 36 | 5 | pulse, still, warp | cherry, festive, love, sting | a cherry drops, hits the floor, bounces up cracked and comes back as a heart |
| [`reel:cherry_tie`](library/reel-cherry_tie.webp) | 3 | 74 | 5 | coin, still | brand, cherry, festive, knot, sting | a pair whose loose stalks tie themselves, stroke by stroke, into the A-Knot |
| [`reel:cherry_bomb`](library/reel-cherry_bomb.webp) | 5 | 65 | 4 | grow, warp | beam, cherry, festive, haze, peak, sting | the cherry bomb: its stalk a fuse fizzing down, a dark beat, a burst of red and green beams |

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
| [`logo:knot`](library/logo-knot.webp) | 2 | 32 | 1 | coin | brand, colour-able, knot | the mark, turning like a coin |
| [`logo:knot_gradient`](library/logo-knot_gradient.webp) | 2 | 32 | 1 | warp | brand, calm, colour-able, knot | the mark in a gradient, a slow wave through it |
| [`logo:knot_echo`](library/logo-knot_echo.webp) | 4 | 64 | 1 | zoom | brand, colour-able, knot | offset print: the mark twice, a little apart, on a zoom pulse |
| [`logo:knot_badge`](library/logo-knot_badge.webp) | 3 | 69 | 1 | coin | brand, colour-able, knot | the mark in a ring, like an enamel pin, turning |
| [`logo:knot_viewfinder`](library/logo-knot_viewfinder.webp) | 3 | 44 | 1 | zoom | brand, colour-able, knot | the mark in four corner brackets, on a zoom pulse |
| [`logo:knot_pair`](library/logo-knot_pair.webp) | 3 | 64 | 1 | scroll | brand, colour-able, knot | two marks scrolling past like a logo band |
| [`logo:knot_halo`](library/logo-knot_halo.webp) | 3 | 56 | 1 | zoom | brand, colour-able, knot | the mark radiating short rays, pulsing |
| [`logo:knot_hexagon`](library/logo-knot_hexagon.webp) | 3 | 45 | 1 | coin | brand, colour-able, knot | the mark in a hexagon, turning |
| [`logo:knot_diamond`](library/logo-knot_diamond.webp) | 4 | 41 | 1 | tumble | brand, colour-able, knot, peak | the mark in a diamond, tumbling |
| [`logo:knot_target`](library/logo-knot_target.webp) | 3 | 86 | 1 | zoom | brand, colour-able, haze, knot | the mark at the end of a tunnel of rings |
| [`logo:knot_rainbow`](library/logo-knot_rainbow.webp) | 5 | 32 | 1 | coin | brand, colour-able, festive, knot, reserved | the mark in every colour, turning |
| [`logo:knot_roundel`](library/logo-knot_roundel.webp) | 3 | 81 | 1 | zoom | brand, colour-able, knot, needs-text | the mark with a short word arched over it |
| [`logo:wordmark`](library/logo-wordmark.webp) | 2 | 60 | 1 | warp | brand, calm, colour-able, type | the wordmark, a slow wave through it |
| [`logo:lockup`](library/logo-lockup.webp) | 2 | 90 | 1 | warp | brand, colour-able, knot, type | the mark over the wordmark: the full signature |
| [`logo:year_lockup`](library/logo-year_lockup.webp) | 3 | 81 | 1 | coin | brand, colour-able, knot, needs-text, time | the mark over a year, turning |
| [`logo:party_lockup`](library/logo-party_lockup.webp) | 2 | 60 | 1 | coin | brand, colour-able, party, type | the party name in two lines, turning like a coin |
| [`logo:party_stack`](library/logo-party_stack.webp) | 3 | 60 | 1 | flip | brand, colour-able, party, type | the party name stacked, big editorial type, flipping |
| [`logo:party_ticker`](library/logo-party_ticker.webp) | 3 | 60 | 1 | scroll | brand, colour-able, party, type | the party name as a ticker |
| [`logo:name_ring`](library/logo-name_ring.webp) | 2 | 139 | 1 | coin | brand, colour-able, party, type | the party name round a ring, like a record label |
| [`logo:name_crawl`](library/logo-name_crawl.webp) | 2 | 60 | 1 | warp | brand, colour-able, party, type | the party name as a title crawl, rippling |
| [`logo:name_echo`](library/logo-name_echo.webp) | 3 | 60 | 1 | flip | brand, colour-able, party, type | the full party title in three bands of colour |
| [`logo:initial_badge`](library/logo-initial_badge.webp) | 3 | 27 | 1 | zoom | brand, colour-able, party, type | the party&#x27;s initial in a hexagon |
| [`logo:ring_text`](library/logo-ring_text.webp) | 2 | 160 | 1 | coin | brand, colour-able, needs-text, type | any words bent round a ring |
| [`logo:wall_beam`](library/logo-wall_beam.webp) | 3 | 34 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_corners`](library/logo-wall_corners.webp) | 3 | 44 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_outline`](library/logo-wall_outline.webp) | 3 | 87 | 1 | warp | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_cross`](library/logo-wall_cross.webp) | 3 | 48 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_ring`](library/logo-wall_ring.webp) | 3 | 73 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |
| [`logo:wall_arcs`](library/logo-wall_arcs.webp) | 3 | 66 | 1 | pulse | beam, brand, colour-able, knot | the wall show: the mark framed by beams, breathing |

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

### Scenes (`scene:`, 141)

| id | energy | points | steps | moves | tags | what it does |
|---|---|---|---|---|---|---|
| [`scene:cherry_orchard`](library/scene-cherry_orchard.webp) | 2 | 135 | 8 | coin, still, warp | calm, cherry, festive | From a bud to a bough: it flowers and ripens, the branch is in blossom, then the whole orchard sways |
| [`scene:cherry_bomb`](library/scene-cherry_bomb.webp) | 5 | 106 | 8 | grow, scroll, spin, still, warp, zoom | cherry, festive, haze, peak | Jackpot, then the bomb: reels, the win, a dark beat, the fuse, the burst, and the wheel spinning it out |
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
| [`scene:knot_overdrive`](library/scene-knot_overdrive.webp) | 4 | 86 | 4 | coin, tumble, zoom | brand, knot, peak | knot overdrive: a knot scene |
| [`scene:knot_still`](library/scene-knot_still.webp) | 1 | 32 | 2 | still, warp | brand, calm, knot | Energy 1: the mark, barely moving |
| [`scene:name_storm`](library/scene-name_storm.webp) | 4 | 60 | 4 | still, tumble, zoom | brand, party, peak, type | name storm: a type scene |
| [`scene:signature_reveal`](library/scene-signature_reveal.webp) | 2 | 90 | 3 | coin, still | brand, party, type | signature reveal: a type scene |
| [`scene:viewfinder`](library/scene-viewfinder.webp) | 3 | 44 | 2 | still, zoom | brand, knot | viewfinder: a knot scene |
| [`scene:echo`](library/scene-echo.webp) | 4 | 64 | 2 | warp, zoom | brand, knot | echo: a knot scene |
| [`scene:badge`](library/scene-badge.webp) | 3 | 69 | 1 | coin | brand, knot | badge: a knot scene |
| [`scene:ticker`](library/scene-ticker.webp) | 3 | 64 | 2 | scroll | brand, party, type | ticker: a type scene |
| [`scene:stack`](library/scene-stack.webp) | 3 | 60 | 2 | flip, still | brand, party, type | stack: a type scene |
| [`scene:knot_ignition`](library/scene-knot_ignition.webp) | 3 | 32 | 6 | coin, still, zoom | brand, knot | Still, then faster and faster, a dark beat, and the mark returns in colour: one look with an arc |
| [`scene:knot_build`](library/scene-knot_build.webp) | 2 | 56 | 5 | still, zoom | brand, knot | knot build: a knot scene |
| [`scene:knot_gallery`](library/scene-knot_gallery.webp) | 3 | 86 | 3 | coin, tumble, zoom | brand, knot | knot gallery: a knot scene |
| [`scene:knot_spectrum`](library/scene-knot_spectrum.webp) | 5 | 32 | 3 | coin, still, tumble, warp | brand, knot, reserved | After midnight only: the mark in every colour |
| [`scene:kinetic_name`](library/scene-kinetic_name.webp) | 3 | 60 | 3 | coin, still | brand, party, type | The party name one word per beat, then whole |
| [`scene:record_label`](library/scene-record_label.webp) | 2 | 139 | 2 | coin, still | brand, party, type | record label: a type scene |
| [`scene:title_crawl`](library/scene-title_crawl.webp) | 2 | 60 | 2 | still, warp | brand, party, type | The name as a title card that grows down the page (small to large), then ripples |
| [`scene:poster`](library/scene-poster.webp) | 3 | 60 | 3 | flip, still, zoom | brand, party, type | poster: a type scene |
| [`scene:wave_ticker`](library/scene-wave_ticker.webp) | 3 | 60 | 1 | scroll, warp | brand, party, type | wave ticker: a type scene |
| [`scene:title_tide`](library/scene-title_tide.webp) | 1 | 110 | 4 | scroll, warp | ambience, brand, calm, party, type | title tide: a type scene |
| [`scene:knot_orbit`](library/scene-knot_orbit.webp) | 2 | 90 | 4 | coin, step, warp | ambience, brand, knot, party | knot orbit: a knot scene |
| [`scene:knot_registration`](library/scene-knot_registration.webp) | 3 | 64 | 4 | coin, scroll, warp | ambience, brand, knot | knot registration: a knot scene |
| [`scene:title_pleats`](library/scene-title_pleats.webp) | 3 | 78 | 4 | coin, flip, warp | ambience, brand, party, type | title pleats: a type scene |
| [`scene:knot_bloom`](library/scene-knot_bloom.webp) | 1 | 101 | 4 | coin, warp | ambience, brand, calm, knot | knot bloom: a knot scene |
| [`scene:title_thread`](library/scene-title_thread.webp) | 2 | 111 | 4 | coin, warp | ambience, brand, party, type | title thread: a type scene |
| [`scene:title_lagoon`](library/scene-title_lagoon.webp) | 1 | 159 | 4 | scroll, warp | ambience, brand, calm, party, type | title lagoon: a type scene |
| [`scene:title_dunes`](library/scene-title_dunes.webp) | 1 | 126 | 3 | scroll, warp | ambience, brand, calm, party, type | title dunes: a type scene |
| [`scene:title_transit`](library/scene-title_transit.webp) | 1 | 126 | 4 | coin, flip, scroll, warp | ambience, brand, calm, party, type | title transit: a type scene |
| [`scene:title_drizzle`](library/scene-title_drizzle.webp) | 1 | 84 | 3 | scroll, warp | ambience, brand, calm, party, type | title drizzle: a type scene |
| [`scene:title_glide`](library/scene-title_glide.webp) | 1 | 72 | 3 | flip, scroll, warp | ambience, brand, calm, party, type | title glide: a type scene |
| [`scene:title_vault`](library/scene-title_vault.webp) | 2 | 105 | 4 | coin, scroll, warp, zoom | ambience, brand, party, type | title vault: a type scene |
| [`scene:title_bridge`](library/scene-title_bridge.webp) | 2 | 115 | 4 | flip, scroll, warp | ambience, brand, party, type | title bridge: a type scene |
| [`scene:title_prism`](library/scene-title_prism.webp) | 2 | 66 | 4 | scroll, tumble, warp | ambience, brand, party, type | title prism: a type scene |
| [`scene:title_groove`](library/scene-title_groove.webp) | 2 | 137 | 3 | coin, warp | ambience, brand, party, type | title groove: a type scene |
| [`scene:title_cassette`](library/scene-title_cassette.webp) | 2 | 70 | 4 | coin, scroll, warp | ambience, brand, party, type | title cassette: a type scene |
| [`scene:title_kite`](library/scene-title_kite.webp) | 2 | 69 | 4 | scroll, warp | ambience, brand, party, type | title kite: a type scene |
| [`scene:title_rooftops`](library/scene-title_rooftops.webp) | 2 | 76 | 3 | scroll, warp | ambience, brand, party, type | title rooftops: a type scene |
| [`scene:title_sundial`](library/scene-title_sundial.webp) | 2 | 86 | 5 | coin, warp | ambience, brand, party, type | title sundial: a type scene |
| [`scene:title_runway`](library/scene-title_runway.webp) | 3 | 74 | 4 | scroll, warp, zoom | ambience, brand, party, type | title runway: a type scene |
| [`scene:title_slalom`](library/scene-title_slalom.webp) | 3 | 60 | 4 | scroll, warp | ambience, brand, party, type | title slalom: a type scene |
| [`scene:title_zip`](library/scene-title_zip.webp) | 3 | 100 | 4 | flip, scroll, tumble, warp | ambience, brand, party, type | title zip: a type scene |
| [`scene:title_meter`](library/scene-title_meter.webp) | 3 | 98 | 4 | scroll, warp | ambience, brand, party, type | title meter: a type scene |
| [`scene:title_pinball`](library/scene-title_pinball.webp) | 3 | 120 | 4 | coin, tumble, warp, zoom | ambience, brand, party, type | title pinball: a type scene |
| [`scene:title_split`](library/scene-title_split.webp) | 3 | 60 | 4 | scroll, warp | ambience, brand, party, type | title split: a type scene |
| [`scene:title_lightning`](library/scene-title_lightning.webp) | 3 | 68 | 4 | coin, scroll, warp | ambience, brand, party, type | title lightning: a type scene |
| [`scene:knot_lake`](library/scene-knot_lake.webp) | 1 | 66 | 4 | coin, scroll, warp | ambience, brand, calm, knot | knot lake: a knot scene |
| [`scene:knot_pendulum`](library/scene-knot_pendulum.webp) | 1 | 67 | 4 | coin, warp | ambience, brand, calm, knot | knot pendulum: a knot scene |
| [`scene:knot_fossil`](library/scene-knot_fossil.webp) | 1 | 87 | 3 | coin, warp | ambience, brand, calm, knot | knot fossil: a knot scene |
| [`scene:knot_void`](library/scene-knot_void.webp) | 1 | 76 | 4 | coin, scroll, warp | ambience, brand, calm, knot | knot void: a knot scene |
| [`scene:knot_bow`](library/scene-knot_bow.webp) | 1 | 64 | 4 | coin, flip, scroll, warp | ambience, brand, calm, knot | knot bow: a knot scene |
| [`scene:knot_glass`](library/scene-knot_glass.webp) | 2 | 67 | 4 | coin, warp, zoom | ambience, brand, illusion, knot | knot glass: a knot scene |
| [`scene:knot_paper`](library/scene-knot_paper.webp) | 2 | 34 | 4 | coin, flip, warp | ambience, brand, illusion, knot | knot paper: a knot scene |
| [`scene:knot_hourglass`](library/scene-knot_hourglass.webp) | 2 | 37 | 4 | flip, scroll, warp | ambience, brand, illusion, knot | knot hourglass: a knot scene |
| [`scene:knot_needle`](library/scene-knot_needle.webp) | 2 | 72 | 4 | coin, flip, warp | ambience, brand, illusion, knot | knot needle: a knot scene |
| [`scene:knot_necker`](library/scene-knot_necker.webp) | 2 | 50 | 4 | coin, flip, warp | ambience, brand, illusion, knot | knot necker: a knot scene |
| [`scene:knot_elevator`](library/scene-knot_elevator.webp) | 2 | 44 | 4 | coin, scroll, warp | ambience, brand, flight, knot | knot elevator: a knot scene |
| [`scene:knot_kite`](library/scene-knot_kite.webp) | 2 | 52 | 4 | scroll, tumble, warp | ambience, brand, flight, knot | knot kite: a knot scene |
| [`scene:knot_torsion`](library/scene-knot_torsion.webp) | 3 | 32 | 4 | coin, warp, zoom | ambience, brand, knot, motion | knot torsion: a knot scene |
| [`scene:knot_receiver`](library/scene-knot_receiver.webp) | 3 | 65 | 5 | coin, flip, scroll, warp | ambience, brand, knot, motion | knot receiver: a knot scene |
| [`scene:knot_impact`](library/scene-knot_impact.webp) | 3 | 40 | 4 | flip, scroll, tumble, zoom | ambience, brand, knot, motion | knot impact: a knot scene |
| [`scene:knot_transit`](library/scene-knot_transit.webp) | 3 | 46 | 4 | scroll, warp, zoom | ambience, brand, knot, motion | knot transit: a knot scene |
| [`scene:knot_zipper`](library/scene-knot_zipper.webp) | 3 | 58 | 4 | coin, flip, scroll, warp | ambience, brand, knot, motion | knot zipper: a knot scene |
| [`scene:knot_launch`](library/scene-knot_launch.webp) | 3 | 49 | 4 | coin, scroll, tumble, warp | ambience, brand, knot, motion | knot launch: a knot scene |
| [`scene:knot_maze`](library/scene-knot_maze.webp) | 3 | 45 | 4 | coin, flip, scroll, zoom | ambience, brand, knot, motion | knot maze: a knot scene |
| [`scene:knot_hypnosis`](library/scene-knot_hypnosis.webp) | 3 | 72 | 4 | coin, flip, warp | ambience, brand, knot, motion | knot hypnosis: a knot scene |
| [`scene:air_estuary`](library/scene-air_estuary.webp) | 1 | 25 | 4 | scroll, warp | ambience, beam, calm, haze | air estuary: a beam scene |
| [`scene:air_accordion`](library/scene-air_accordion.webp) | 2 | 34 | 4 | coin, scroll, warp | ambience, beam, haze | air accordion: a beam scene |
| [`scene:air_cathedral`](library/scene-air_cathedral.webp) | 1 | 34 | 3 | scroll, warp, zoom | ambience, beam, calm, haze | air cathedral: a beam scene |
| [`scene:air_reed_bed`](library/scene-air_reed_bed.webp) | 2 | 27 | 3 | coin, scroll, warp | ambience, beam, haze | air reed bed: a beam scene |
| [`scene:air_fork`](library/scene-air_fork.webp) | 3 | 24 | 4 | coin, flip, scroll, warp | ambience, beam, haze | air fork: a beam scene |
| [`scene:air_equinox`](library/scene-air_equinox.webp) | 1 | 38 | 3 | coin, scroll, zoom | ambience, beam, calm, haze | air equinox: a beam scene |
| [`scene:air_cut_glass`](library/scene-air_cut_glass.webp) | 2 | 37 | 4 | coin, warp, zoom | ambience, beam, haze | air cut glass: a beam scene |
| [`scene:air_stairwell`](library/scene-air_stairwell.webp) | 2 | 30 | 3 | coin, scroll, zoom | ambience, beam, haze | air stairwell: a beam scene |
| [`scene:air_nautilus`](library/scene-air_nautilus.webp) | 1 | 35 | 3 | coin, warp, zoom | ambience, beam, calm, haze | air nautilus: a beam scene |
| [`scene:air_pinwheel`](library/scene-air_pinwheel.webp) | 3 | 40 | 4 | coin, flip, warp, zoom | ambience, beam, haze | air pinwheel: a beam scene |
| [`scene:air_loom`](library/scene-air_loom.webp) | 3 | 36 | 4 | coin, flip, scroll, warp | ambience, beam, haze | air loom: a beam scene |
| [`scene:air_ribbon`](library/scene-air_ribbon.webp) | 2 | 34 | 4 | coin, scroll, warp | ambience, beam, haze | air ribbon: a beam scene |
| [`scene:air_sundial`](library/scene-air_sundial.webp) | 2 | 24 | 3 | coin, scroll, zoom | ambience, beam, haze | air sundial: a beam scene |
| [`scene:air_undertow`](library/scene-air_undertow.webp) | 1 | 34 | 3 | flip, warp | ambience, beam, calm, haze | air undertow: a beam scene |
| [`scene:air_shutters`](library/scene-air_shutters.webp) | 2 | 24 | 4 | flip, scroll, warp | ambience, beam, haze | air shutters: a beam scene |
| [`scene:air_pendulum`](library/scene-air_pendulum.webp) | 2 | 37 | 3 | coin, warp, zoom | ambience, beam, haze | air pendulum: a beam scene |
| [`scene:air_iris`](library/scene-air_iris.webp) | 2 | 52 | 3 | coin, warp, zoom | ambience, brand, haze, knot, party | air iris: a knot scene |
| [`scene:air_prism`](library/scene-air_prism.webp) | 2 | 45 | 3 | coin, scroll | ambience, brand, haze, knot, party | air prism: a knot scene |
| [`scene:air_marquee`](library/scene-air_marquee.webp) | 2 | 60 | 3 | coin, scroll, warp | ambience, brand, haze, party, type | air marquee: a type scene |
| [`scene:air_inscription`](library/scene-air_inscription.webp) | 1 | 90 | 3 | warp, zoom | ambience, brand, calm, haze, party, type | air inscription: a type scene |
| [`scene:eyes_in_the_dark`](library/scene-eyes_in_the_dark.webp) | 1 | 114 | 3 | flip | calm, dark, safari | eyes in the dark: a safari scene |
| [`scene:night_tracks`](library/scene-night_tracks.webp) | 2 | 75 | 7 | flip, still | animal, dark, safari, vendor | night tracks: a safari scene |
| [`scene:great_migration`](library/scene-great_migration.webp) | 3 | 35 | 5 | flip, scan, scroll, spin, step, warp | animal, safari, vendor | great migration: a safari scene |
| [`scene:savanna_sunrise`](library/scene-savanna_sunrise.webp) | 2 | 43 | 8 | scroll, step, still, warp | calm, dawn, safari, vendor | savanna sunrise: a safari scene |
| [`scene:savanna_sunset`](library/scene-savanna_sunset.webp) | 1 | 43 | 7 | flip, still, warp | calm, dusk, safari | savanna sunset: a safari scene |
| [`scene:tall_grass`](library/scene-tall_grass.webp) | 2 | 45 | 4 | flip, scan, step, warp | animal, calm, safari, vendor | tall grass: a safari scene |
| [`scene:storm_on_the_plain`](library/scene-storm_on_the_plain.webp) | 3 | 28 | 6 | coin, colour-chase, scan, scroll, spin, step, still, warp | haze, safari, vendor | storm on the plain: a safari scene |
| [`scene:fireflies_at_dusk`](library/scene-fireflies_at_dusk.webp) | 1 | 38 | 3 | coin, flip, warp | calm, dark, haze, safari | fireflies at dusk: a safari scene |
| `scene:creature_feature` | 3 | — | 5 | flip, scan, still | animal, safari, vendor | creature feature: a safari scene |
| [`scene:cherry_knot`](library/scene-cherry_knot.webp) | 3 | 80 | 8 | coin, pulse, still | brand, cherry, festive, knot | cherry knot: a knot scene |
| [`scene:draw_ask`](library/scene-draw_ask.webp) | 3 | 88 | 8 | still | draw, sign, signage | draw ask: a sign scene |
| [`scene:draw_portrait`](library/scene-draw_portrait.webp) | 2 | 145 | 12 | still | draw, sign, signage | draw portrait: a sign scene |
| [`scene:draw_beam`](library/scene-draw_beam.webp) | 2 | 145 | 11 | still | draw, sign, signage | draw beam: a sign scene |
| [`scene:draw_frame`](library/scene-draw_frame.webp) | 2 | 145 | 10 | coin, still | draw, sign, signage | draw frame: a sign scene |
| [`scene:draw_still`](library/scene-draw_still.webp) | 1 | 145 | 3 | still | draw, sign, signage | draw still: a sign scene |
| [`scene:draw_trail`](library/scene-draw_trail.webp) | 2 | 145 | 7 | still | draw, sign, signage | draw trail: a sign scene |
| [`scene:draw_gallery`](library/scene-draw_gallery.webp) | 2 | 145 | 8 | still | draw, sign, signage | draw gallery: a sign scene |
| [`scene:chip_flip`](library/scene-chip_flip.webp) | 2 | 116 | 11 | coin, still | chip, sign, signage | chip flip: a sign scene |
| [`scene:chip_spinner`](library/scene-chip_spinner.webp) | 2 | 137 | 3 | flip, still | chip, sign, signage | chip spinner: a sign scene |
| [`scene:chip_door`](library/scene-chip_door.webp) | 2 | 92 | 11 | coin, spin, still | chip, sign, signage | chip door: a sign scene |
| [`scene:chip_forgot`](library/scene-chip_forgot.webp) | 3 | 151 | 7 | coin, grow, still, warp | chip, sign, signage | chip forgot: a sign scene |
| [`scene:chip_exit`](library/scene-chip_exit.webp) | 2 | 145 | 9 | coin, still | chip, sign, signage | chip exit: a sign scene |
| [`scene:chip_last_call`](library/scene-chip_last_call.webp) | 3 | 116 | 13 | coin, still | chip, sign, signage | chip last call: a sign scene |
| [`scene:fireworks_show`](library/scene-fireworks_show.webp) | 5 | 81 | 6 | colour-chase, scroll, step, zoom | festive, fire, reserved | fireworks show: a fire scene |
| [`scene:year_one`](library/scene-year_one.webp) | 4 | 106 | 3 | coin, tumble, warp, zoom | brand, festive, reserved, type | 2027, three ways: gold, with the mark, and the rainbow wave |
| [`scene:last_orders`](library/scene-last_orders.webp) | 2 | 100 | 3 | coin, step, still | brand, time, type | Before midnight only: the old year, turning |
| [`scene:logo_sting`](library/scene-logo_sting.webp) | 3 | 32 | 2 | coin, still | brand, knot | the phase change: a dark beat, the mark traces in, then turns in the phase&#x27;s colours |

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
