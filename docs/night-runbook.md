# Night-of runbook

What to check, how to start the night, and what to do when something goes wrong. Commands run from the repo
folder in a Terminal window (macOS gives Bluetooth permission to the terminal app, so use the same one each time).

## Song identity preflight

After adding music or scored tracks, refresh the relevant Spotify playlist export with
`.venv/bin/python -m tools.playlist fetch <playlist link>`, then run:

```bash
.venv/bin/python -m tools.playlist identities
```

This checks the live registry using simulated Mix-shortened tracks, including new/unmapped Spotify IDs and
local-file metadata. It does not start Spotify, send lasers or change playback. Review any failures before the
night. Keep remix/edit labels in the score's TITLE and the lead artist in ARTIST, and keep DURATION equal to
its source audio's full length (not Spotify Mix's shortened ending). The runner registers matching IDs from
exports automatically and logs unverified possible Mix trims when it falls back to exact title/artist matching.

## Latest audio measurement — 19 December 2026

Spotify playing **Run — MPH, EV & Chris Lorenzo** through the Sony amplifier over a **1 m 3.5 mm-to-RCA cable**:
two independent waveform comparisons against the local song, recorded through the MacBook Pro microphone,
measured **54.8 ms and 58.9 ms** of delay. Use **`--audio-latency 0.06`** (or **0.06 s** in the phone's Sound delay).
This replaces the previous **0.46 s Bluetooth** measurement for this wired setup. No live runner setting was changed.

The onset/beat-based `tools.latency` readings disagreed (-0.832 s and +0.943 s); direct waveform matching resolved
the repeated-beat ambiguity. Do not use the checker's clamped 0.00 s suggestion from that attempt.

The existing **1 m cable is the chosen final setup**. On 19 December, **Run** looked in sync on the wall at
0.06 s and the runner followed a natural Spotify Mix handover from **Unconditional** to **Mirage**. During the
power-cycle retest, the Mac logged reconnection about **2 s** after it detected the drop, and the runner sent
the next in-time song cue within **4.5 s**. Recheck timing if the audio route or amplifier mode changes.

## Midnight soundtrack

### Start at 23:58 with the real projector and Spotify

With the operator present, the entire beam path clear and Spotify playing on the Mac,
double-click `Rehearse-NYE.command` in the repository root or run it from iTerm2. It runs this command in Terminal.

```bash
.venv/bin/python -u -m tools.night --send --spotify --audio-latency 0.06 --nye-audio local --at 23:58 --govee off --countdown-only
```

After the library loads, the runner allows five seconds for the Bluetooth connection.
The five-second fade starts about 40 seconds after the 2:00 graphic. Spotify pauses for 15 seconds
as GATHER ROUND, NYE COUNTDOWN and SHOW INCOMING appear. The Eagle Rock recording starts
just after the 1:00 marker. The clock ticks down to 0:57 before the song visuals take over.
Midnight is two minutes after the 2:00 graphic. The runner leaves
the room lights alone and sends power-off at 00:04:23 (6 minutes 23 seconds after the 2:00 marker).
Keep the window open until Firefly fades in and the command finishes, about seven seconds after power-off.
For immediate laser off type `!` and press Return in that window.
Confirm the wall goes dark. The launcher refuses a second simultaneous launch.

### Automatic handover

For the real night the local `NYE_AUDIO = "local"` setting arms one fade when the usual
`--send --spotify` command is running. The shared default is off. Use `--nye-audio off` to leave
playback untouched. Rehearsals require an explicit source. Dry runs and simulations never launch music.

For an **audio-only test** play a different song in the Spotify desktop app on this Mac, through
the wired amp. This command changes real playback. It leaves the projector alone.

```bash
.venv/bin/python -u -m lightelf.nye_audio --source local --rehearse 95 --audio-latency 0.06
```

Expect the fade about 15 seconds in, followed by 15 seconds of silence. The terminal prints MIDNIGHT at 95 seconds. Listen for the
first kick at that instant. Look for `local MP3 scheduled from 0.000s` and the MP3 position error.
Only the Spotify URI path makes corrective seeks.
Allow Terminal to control Spotify in macOS Automation before the night. Leave Spotify running locally,
keep its volume audible, and avoid changing the queue, playback device or position during the takeover.

In the 19 December rehearsal Spotify failed to cue the local URI. The Mac played
`music/eagle-rock.mp3` from 0.383 s to keep the kick at midnight. The operator confirmed the
kick and white star landed together with 0.06 s delay. Use the direct file path from the start.
Spotify stays paused for ten seconds after the recording ends at 00:04:16.77. The runner requests
**Firefly by Mura Masa and Nao** in the configured private playlist at about 00:04:26.77, allowing for the wired delay.
Spotify launch time can vary. The three-second fade-in follows playback confirmation. A manual
selection or resumed playback takes precedence, including during the quiet interval.
The private file `music/playlist/after-eagle-rock.txt` holds the playlist ID followed by one track ID
per line. The runner checks the exact recording against this list. Look for `playlist playing Firefly`.
If the snapshot is missing or playback fails, check Spotify and start Firefly manually if needed.
The optional `--nye-audio spotify` tries the URI first with the file as backup.

In local mode the Mac schedules the MP3 about 27 seconds before playback, ahead of the Spotify
fade. Look for `local MP3 scheduled from 0.000s`. If Spotify gives a bad answer or ignores the pause, the
runner keeps trying about once a second until the recording ends. If the playlist is still audible, pause it on the phone.
Spotify errors cannot cancel the scheduled file. A completed fade stays down on a pause failure
until the end of the ten-second gap or shutdown. Check Firefly manually if Spotify was unavailable.
The runner checks the MP3 every second. If it stops, or the Mac refuses to start it, the runner rejoins at
the elapsed position, so the kick stays on midnight. Spotify is left playing until the MP3 is scheduled.
A muted or unavailable Spotify app leaves the file at its own default gain. The Mac output
volume stays unchanged.
The countdown stays on time even without audio. If the night restarts after the fade has begun, the MP3
rejoins at the right second and Spotify is paused. The optional Spotify source is left alone, since Spotify
keeps playing through a restart.
The show is timed to 00:00 GMT on 1 January 2027. The target audible start is 23:59:00.540.
Start the night runner well before 23:50. The setting by itself does not start a process.

## The afternoon before

1. **The code still passes:** `.venv/bin/python -m unittest discover -s tests -t .`
2. **A short rehearsal on the real laser and Spotify.** Midnight is 15 minutes from now. Use the Govee app for the room lights.

   ```bash
   .venv/bin/python -u -m tools.night --send --spotify --audio-latency 0.06 --nye-audio local --rehearse 900 --govee off
   ```

   Play Spotify through the party speakers using the final wired connection, so the
   countdown is rehearsed under the night's real conditions. Start with **Run** at the measured 0.06 s delay.
   With Mix on, let two songs with shows transition naturally and check the incoming look lands with the beat.
   A `Mix handover` log means the runner joined at Spotify's reported position, which can already be several
   seconds into the new track. Then skip to a song without a show and quit Spotify to check the set list fills in.
   Also test two projector recovery cases in the room:
   - **Unplug the projector for 5 seconds** mid-song. Within a few seconds of it booting, the log says `link up`
     and the wall shows the song's look again (not the projector's own demo).
   - **Open the projector's phone app** and let it connect, then close it. The log shows `link problem` while the
     app holds the projector, and the night takes it back once the app lets go.

   Press Ctrl-C when done, then `.venv/bin/python -m tools.off` (Ctrl-C leaves the
   last look on the wall).
3. **The sound delay.** Play a song that has a show through the speakers you'll use on the night and run
   `.venv/bin/python -m tools.latency`. The current wired measurement is **0.06 s** (see above); confirm it with
   the final setup. If repeated readings disagree, verify the waveform match before changing the setting.
   Pass the measured result as `--audio-latency`. You can nudge it from the phone during the night.
4. **The Mac:**
   - plugged in, lid open;
   - Focus (Do Not Disturb) on, so no notification sound plays through the party speakers;
   - automatic macOS updates off;
   - Terminal set to ask before closing a window with something running;
   - optionally `sudo pmset -a disablesleep 1` (undo with `0` the next day).
5. **The projector:** close its phone app, or turn the phone's Bluetooth off (the projector takes one
   connection). Calibrated to the wall (`tools.calibrate`).
6. **Spotify:** the desktop app is signed in and plays through the party speakers. Mix and crossfade are fine.
7. **Optional phone controls:** add `--console` if you want the Safari controls. The Terminal controls work
   without it. The local `GOVEE_AUTO = False` leaves all room lighting to the Govee app.
   Keep `--govee off` on the command line to make that explicit even on another setup.

## Start the night

Double-click `Start-NYE.command`, or run it in Terminal:

```bash
./Start-NYE.command
```

It checks Bluetooth permission, mains power, the sound output and volume, Spotify, the MP3 and Firefly. Fix any
line marked `!!`, or press Return to start anyway. Then it runs this command, which also works by hand:

```bash
.venv/bin/python -u -m tools.night --send --spotify --audio-latency 0.06 --govee off
```

Only one live runner can use the laser at a time, rehearsals included. A second one says so and stops.

Start the runner before 21:30 so it can connect and keep the projector off in standby. At 21:30 it powers on
for the warning and a quiet opening. A late start joins the schedule in progress. The Spotify playlist can run
all evening. Synced track visuals become eligible at 22:30. The runner keeps the Mac awake and logs to
`logs/night-*.log`.
Type `!` in the runner's Terminal and press Return for panic OFF. Use `r` to resume. The optional phone console
also shows the log.

The Art Matrix countdown is installed, enabled and set to UK time, verified on the panel on 19 December.
It and the laser target **00:00 GMT on 1 January 2027**. Keep the Mac's time automatic and its time zone on
Europe/London. The runner logs its offset from Apple's time server before the countdown lock. Around **23:57**,
check the panel log for `clock: counting down from NTP`. If internet sync fails, the panel uses its own clock
and may be a second or two off.

If the runner crashes in the countdown it is back in a few seconds: the song shows, which take longest to build,
wait until the last countdown look. Until about T-3:30 it also asks the projector whether it is still alive in the
quiet gaps, and reconnects after two unanswered questions. At 05:01 it keeps trying for two minutes to switch the laser off.

## Trying an ambience scene

The party title and A-Knot scenes rotate through the set when a song show is not playing. To try one now,
enter `music off` in the runner, then `s title_tide`. Enter `music on` to hand control back to Spotify.
There are 66 ambience scenes, spread across the night's phases. Try `s title_cassette` for the title,
`s knot_glass` for the A-Knot through a moving lens, or `s air_loom` for interwoven sheets in haze.
List every name with `.venv/bin/python -m tools.library list --kind scene --tag ambience --ids`.
Use the name after `scene:` with `s`. Pure aerial scenes rotate only when the plan uses haze. A scene
with a wall alternative uses it when haze is disabled.

## When something goes wrong

| What you see | What to do |
|---|---|
| Anything unsafe or wrong on the wall | Hold **Hold to switch the laser off** on the phone for 1 s (or type `!`). The phone distinguishes requested/queued OFF, OFF command sent, and failed/unconfirmed delivery. **Check the wall is dark** even after the command is sent. If delivery fails or stays unconfirmed (or the log says `PANIC NOT DELIVERED`), switch the projector off at the wall. Panic blocks cues through reconnects and restarts until **Switch the laser back on** (`r`). |
| The DJ is playing, not Spotify | Nothing to do: the set list plays. Steer it with the energy buttons, Haze / Shapes / Logo, Scenes and Go big. |
| A song show is early or late | Nudge the sound delay on the phone: raise it if the laser is early. |
| Speeches | **Go dark**, then **Resume**. Hard cues (the countdown) still play. |
| `link problem` / `LINK DOWN` in the log | The night reconnects by itself and puts the current look back. If it keeps failing: is the projector on, and is a phone app connected to it? |
| The night crashed | It restarts itself where it was within a few seconds (`THE NIGHT CRASHED` in the log). If it doesn't come back, run the start command again: the laser and the Eagle Rock MP3 both rejoin at the right moment. |
| The phone says the Mac isn't answering | Same Wi-Fi? Is the Mac awake and the night still running in Terminal? |
| Room lights stayed off after midnight | Turn them back on in the Govee app. The night runner leaves them alone. |
| **Apply changes** is refused | It says why: too close to the countdown, the laser is off or held, the lights are switching, or the changes don't build. The night carries on unchanged. |
| The log says `on battery` | Plug the Mac in: on battery it can still sleep. |

Inside the countdown (T-10:15.61 to T+4:23) only panic and resume work; everything else is refused, so nothing
can cut into it.

## Afterwards

The night switches the laser off at its end (05:01). If you stop it earlier, run
`.venv/bin/python -m tools.off`. If you used `disablesleep`, run `sudo pmset -a disablesleep 0`.
