# How the first picture-led show was made (Run!, MPH ft. Chris Lorenzo & EV)

A case study in turning a text-led show into a picture-led one. Read it before scoring a new song, and when a
user says a show is "just text" or asks for "emojis", "graphics" or "more animation".

## Where it started

The first cut of Run! followed the Delilah recipe: every sung line written onto the wall as it was sung, in
changing fonts and colours, with beams between. It measured fine in the drops, but the verse and bridge came in at
about one visible change a second: a line of text a bar. The user watched it on the review page and left four
notes on the verse:

| Note (paraphrased) | What it was really asking for |
|---|---|
| "maybe have a racing flag?" on the racing line | draw the thing the line names |
| "make it blurry and even seeing double?" on the vision line | treat the words themselves as an image of the feeling |
| "heart - crack it with death skull?" on the heart line | let the picture change as the song's story moves on |
| "a good mix of text but also graphics/emojis/animations" | make this the rule for the whole show, not four fixes |

Then, generalising: "have way more emojis/images and animation that line up with the lyrics being said." That
became the default for every music show (the section "Pictures first, on the words" in SKILL.md).

## What we built

1. **A pictogram kit** (`shows/icons.py`): about 30 emoji-like icons drawn as a few single strokes, 5-50 points
   each, in a ±100 box. Each has 2-4 *steps* (the same picture a moment later: a heart small then big, a jaw shut
   then dropped, a runner's two strides) and a firmware motion that suits it (zoom pulse for a heartbeat, warp for
   a flag or blur, rotate for a dizzy spiral). Small point counts matter: an icon arrives in a fraction of a
   second, so two can land in one bar.
2. **A treatment for words**: `icons.double_vision` prints a frame twice in two colours, out of register, with a
   rougher ghost copy, and the firmware warp makes it swim. It costs about 1.8x the word's points, so it gets a
   whole bar.
3. **`Score.picture`**: lands each part of a frame on its word's measured onset; the cue records what should be on
   the wall when, so a test can hold every picture to within 0.1 s of its word.
4. **A storyboard per line**: for each sung line (by section and index), the drawable word, its picture on each
   pass, and how the pictures tell the song's story across repeats:
   - vision line: an eye swimming out of focus, then two pairs of eyes seen double, then the key word doubled;
   - head line: a dizzy face, a spinning spiral, a tangle;
   - hands line: a shaking hand, two trembling hands; then the racing flag, a stopwatch, a runner heading for it;
   - heart line: beating, bigger with a heartbeat trace, then on the pass that asks if they're dead it cracks in two and a skull
     rises between the halves;
   - bridge: a room whose walls step in a syllable at a time, friends waving, a map pin, strangers with
     question-mark heads, a rocket and lightning, sparkles; the calm: breathing lungs and a wave.

The result: 55 picture frames against 18 text-only ones (counts, shouts, credits), and the verse's change rate
nearly doubled.

## What we learned

- **Text-led reads as slow even when it's well animated.** Words are expensive (a full line is about 144 points
  and 1 s to send), so a text-led verse can only change about once a bar. Icons are cheap, so pictures double the
  pace for the same airtime.
- **The best picture is literal and on the word.** The user's notes all asked for the thing named, at the moment
  it's sung. Abstract beams between lines don't replace that.
- **Let the picture carry the story across repeats.** A repeated lyric is an opportunity: the same icon in its
  next state (beating, breaking, skull) is more striking than a new font on the same words.
- **Draw the feeling, not the substance.** One line alludes to drugs; it got three question marks. Keep imagery
  party-safe.
- **Budget honestly.** Two frames a bar is the ceiling; a cheap icon on the line's first word and a richer frame on
  its last works well. Swapping strobing beam bars for picture bars made the drops a little calmer (lit motion
  about 16-17 down to 14-15), which is a trade-off to show the user rather than hide.
- **Word onsets inside a line are estimates** (about a quarter beat) in a dense mix; say so, and let the user's
  review notes settle the uncertain ones.
- **Icons are a shared asset.** They're useful far beyond one song: the night set list and later songs should
  pick from the same kit (and the shared library) rather than redraw.
