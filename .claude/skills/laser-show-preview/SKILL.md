---
name: laser-show-preview
description: Render a Light Elf laser show from this repo to a video (with the song, optionally as seen in haze), put it on a review page where the user leaves timestamped notes, then read those notes and fix the show. Use whenever the user is away from the projector and wants to watch or review a show, asks for a video, preview, haze preview or reel, pastes or mentions review notes ("at 0:33 …", "#21 [bar 17] …"), says the preview looks out of sync, or asks what a change will look like before trying it on the laser.
---

# Previewing a show and working from review notes

The user is often away from the laser (and the laser hurts to watch for long), so the fastest feedback loop is:
render a video, let them annotate it, fix exactly what they flagged, re-render. The renderer simulates the laser;
it isn't a capture, so say "simulated preview" and keep anything unseen on the real hardware on the to-verify list.

## Render

```bash
.venv/bin/python -u -m tools.render_video                         # the NYE countdown -> renders/countdown.mp4
.venv/bin/python -u -m tools.render_video --from -30 --until 30   # part of it (seconds from midnight)
.venv/bin/python -u -m tools.render_video --signage               # every sign once
.venv/bin/python -u -m tools.render_video --song delilah --haze   # a song show, muxed with music/<song>.mp3
```

- Add `--cues-json renders/review/<show>.json` to write the cue list the review page shows (song shows get a
  `[bar N]` tag = the bar the look lands on).
- `--haze` draws every lit point as a beam from the projector's aperture through drifting noise fields, so a single
  beam is blinding and a big drawing is faint, as in a real hazy room. Use it for any show meant for a haze machine.
- Renders take minutes: run long ones in the background and do something else meanwhile.
- What's simulated: drawn frames (exact points, with the firmware motion approximated, and optional trace-in during
  transmission for song previews), Program scenes (from `lightelf/data/program_graphics.json` and webcam stills), Line-family
  built-ins (the app's own preview animations). The motion speeds are educated guesses until filmed on the laser.
- Output goes to `renders/` (gitignored), never to the repo. Public previews are a separate step (see
  `publish-laser-repo`).

## Checking the shared NYE show

Use the private recording and the same cue list as the night runner. From the repo root run

```bash
.venv/bin/python -m tools.countdown --no-previews
.venv/bin/python -m tools.night --no-previews
.venv/bin/python -m tools.night --simulate --speed 600 --at 23:49 --govee off
.venv/bin/python -m unittest tests.test_countdown tests.test_nye_audio tests.test_nye_rehearsal tests.test_ambience_integration tests.test_portable
.venv/bin/python -m tools.render_video --countdown-audio --from -600 --until 263 --fps 12 --out renders/Midnight-2027.mp4 --cues-json renders/Midnight-2027.json
.venv/bin/python -m tools.render_video --countdown-audio --haze --from -60 --until 263 --fps 12 --out renders/Eagle-Rock-Live-Haze.mp4
```

- Convert a cue to video time with `cue.at - start`. Midnight is at 10:00 in the full cut and 1:00
  in the haze cut. For an earlier change, inspect the full cut. Verify audio and video stream lengths
  and check the recording against the kick at midnight. The private render omits the live playlist.
- Countdown previews switch on completed frames. Measure uninterrupted reading time on
  `show.build(nye_countdown.cues())` using `next_cue.send_start - cue.at` and use the lock end for the
  last card. Check the full party title, small lettering, official artwork and the no-artwork fallback.
  Check individual letter shapes on dense cards. A missing bowl can leave only the diagonal of an R.
  Redistribute the line budgets and inspect the final export again, including the smaller wall in haze.
  Inspect adjacent frames for a setup and reply. Join split credits in order to check the entire sentence.
- For a full countdown with the playlist handover, keep the wall dark from the rehearsal cutoff and
  mark the return in the preview footer only. Use the recording duration and the configured return delay.
  For long chaptered MP4s, set `-movie_timescale 1000` and check every chapter with ffprobe. A valid
  audio and video duration can hide chapter markers that all seek to the beginning.
- After a change during rendering, replace stale video and cue files together. Check the exported frames
  at the edited times. An offline simulation verifies timing and layout. Physical flicker, wall orientation,
  audio handover and actual darkness after power-off still need rehearsal.

## Look before you send it

- Measure it: `.venv/bin/python -m tools.video_sync renders/<file>.mp4 --marks 0:intro,35.6:drop1,...` reports lit
  motion and changes per second per section (targets are in the `music-laser-show` skill).
- Pull frames around every drop, hook and text moment and look at them:
  `ffmpeg -ss 33.5 -i renders/x.mp4 -frames:v 1 /scratch/f.png`, or a strip of several into one sheet. Numbers
  missed broken lettering once (every O drawn as a V); eyes caught it.

## The review page

The review page is a private claude.ai artifact (built from `renders/review/index.html`): one tab per show, each
with its video, the clickable cue list from the JSON, and a "note at this moment" box. Notes are kept in the
browser and come back to you when the user taps "Copy all notes" and pastes them, as lines like:

```
[song] reel 0:33 #21 [bar 18] Hook 2: the first word group writes itself in …
  these words show before she's even sung them
```

- To update it: list its files, then republish only the changed ones (`<show>.mp4`, `<show>.json`) on top of the
  live version. Tell the user you "updated" the page, and which tab to open.
- Keep the private version (song, lyrics, party name, logo) on the review page; the public repo gets a separate
  silent render.

## Working through notes

1. **Find the cue.** The note's `#n` is the cue index and the `reel` time is where they paused. The look on screen
   at a moment is the last cue whose `at` is ≤ that time; a frame that's still tracing in started a little earlier.
2. **Find what they mean, from the audio when it's about timing.** "Hasn't been said yet" means the look is early
   against the vocal; measure the vocal rather than guessing (see `music-laser-show`, "Landing words on the vocal").
3. **Fix the cause in the show module, not the symptom**, and pin it with a test (e.g. "the hook lands on the
   vocal" asserting the cue's landing time).
4. Re-run the dry runs and tests, re-render, update the page, and reply per note: what changed, or why the note was
   already handled (an old note may refer to a version that's since changed).

## "The video is faster than the audio"

Check in this order and say what you measured:

1. The file: `ffprobe` both streams; durations and frame rate should match and the player adds no offset.
2. The beat grid against the song's kicks (onset times vs `bar(n, beat)`): a good grid is within ~20 ms all song.
3. Projector-clocked step lists: their period vs the beat over the bars they play (lists drift a few ms per bar;
   resend at least every 8 bars).
4. Text: a frame is drawn as it arrives, so words appear up to a second before their landing time. That's real
   behaviour, but it reads as "early" if the landing time itself is early.
5. Lyrics placed from the song's structure rather than measured from the vocal: typically a bar out.
6. Strobes at a third of a beat against straight 16th hi-hats can feel "faster" even when bars line up.

If everything measures in sync, ask the user for a note at the exact moment instead of changing things blindly.

## What the video can't show

The renderer always opens a scene list on its second step and shows every card. The projector doesn't always (see
`lightelf-laser`). After a wall run, record it (`tools.webcam --record`), line the video up with `logs/night-*.log`, and
make a frame sheet around each cue: a cue logged on time can still be missing from the wall.
