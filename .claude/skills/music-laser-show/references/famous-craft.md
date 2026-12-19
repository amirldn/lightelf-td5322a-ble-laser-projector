# How the best song show was made (Famous, shows/tracks/famous.py)

Famous was built twice, by two different models, from the same brief. A blind review preferred this one, and the
user agreed it was clearly better. The difference was not in the code helpers; it was in how the show was planned.
Do these things, in this order.

## 1. Write the storyboard first, in the module's docstring

Before any cue, the docstring says:
- **The grid and how it was measured**: the tempo, the first downbeat, and the evidence ("the snare sits on beats 2
  and 4 of every bar with drums; the bass comes in exactly on the bar line at bars 6, 14 and 28"). The automatic
  analysis read Famous at 174 BPM; the song is 87. Never trust the analyser's tempo without checking it.
- **The sections as whole bars**, one line each, in the song's own terms (sung intro, beat comes in, three verse
  quatrains, sung hook, chant, beat switch, outro), not dance-music terms forced onto it.
- **What the show scores in each section** and why: the story each part tells.
- **The colour plan**: a colour per section with a meaning (violet for the sung hook, gold for fame, cyan to gold to
  red through verse 1, green for verse 2, the sample's own culture's colours at the beat switch), and the one
  moment the rainbow is allowed.
- **The credits**: what is said, where.

If you can't write that paragraph, you don't know the song well enough to score it yet.

## 2. One energy arc, with a signature motif that escalates

- Pick one shape tied to the song (Famous: a 30-beam star) and bring it back at the big moments, bigger each
  time: gold, white and red when the beat first comes in; white, gold and red at the beat switch; the full rainbow,
  out of a strobe riser and a blackout, at the peak. The motif is how the room feels the song building.
- Motion climbs section by section to the peak and winds down after it (measure it with tools/video_sync.py: the
  beat coming in measured 18.7 per lit pixel, above Run's 12.3).
- `PEAK = <bar>`: no frame or list has more than three colours before it, and a test pins that.

## 3. A word that keeps coming back never looks the same twice

Famous ends each verse quatrain on its title word: six times, six treatments, chosen by one function
(`the_word(k, room)`): in gold with rays bursting round it; under a star; a star struck out; a crowd of strangers
for the line that means the opposite; seen double, out of register; in fire under a crown. Write a rotator like
that for any hook word or repeated line.

## 4. Score the words literally, and the ad-libs too

- Every sung or rapped line gets the thing it names, whole on the wall as its word starts (map pin, camera and
  flash, crown, shopping bag, balloons, a car, a house, a jet, the sun). One frame per picture.
- A repeated sung hook is a small story told in pictures, and the story changes each time it comes round (a figure
  alone, a heart that cracks, birds for freedom; then a heart that beats, a family, a sunrise; at the end the same
  in gold).
- A chant is call and response: the picture on the call, a sparkle on every answer.
- The hype man is a gift: lighters when he asks for lighters, a dancer who moves on every beat, a question mark for
  each of his questions, a stopwatch when he says time is up, an arrow one way and then the other, a crowd with its
  hands up.
- Lines that swear or go for a named person get a picture or a beam hit, never the words (a hashed blocklist guards
  any word the show would pick; `key_word` returns a clean word or none).

## 5. The helpers that kept it honest

A `Score(motion.Score)` subclass with four moves; copy them:
- `pic(n, beat, what, points, motion)`: one picture, whole on bar n + beat, thinned to the room the wire has since
  the cue before. If there is no room at all it is left out and **noted in `self.missed`**: a test asserts `missed`
  is empty, so nothing is silently dropped.
- `lit(n, label, specs)`: beams on a bar, if the list can be sent in time (else noted in `missed`).
- `rise(n, label, lit)`: an accelerating strobe, if there is time after the cue before.
- `hit(n, label, points, motion)`: the downbeat a drop lands on: a blackout cue and then the frame when there is
  time for both, otherwise one frame that is dark first (a dark lead before a single shape works on the projector).
- `steady(built)`: after building, take the size pulse (cnf 5) off any frame replaced within a bar and a half (on
  the real laser it is caught mid-pulse, as a dot) and give it a gentle warp instead.

## 6. Tests that pin the design, not just the build

The grid (bar n's time), the bars drops land on out of a blackout, the rainbow only from `PEAK`, no lyric text in
labels, every frame at most 160 points and inside +-340, `missed` empty, and the show building with and without
the lyrics page.

## What the other build did better (do these too)

- Draw new pictures as `icons.Icon` entries and register them with `icons.add(...)`, so every other show and the
  all-night set can reuse them. Famous's own pictures are bare functions, which nothing else can use.
- A lead character or object that the story follows from start to end (a star that is drawn, made, broken,
  crowned, then named in lights).
- Bookends: the outro answers the intro (a sunset for the hook's sunrise; the title in lights at the start and
  the end), then the credits, rather than long text cards held over the music.
- Keep at least 0.1 s of slack on every send (Famous had ten cues under that).
- Avoid a small, mostly still picture in the middle of the peak (Famous's stopwatch at the rainbow peak is a hole).
