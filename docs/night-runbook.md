# Night-of runbook

What to check, how to start the night, and what to do when something goes wrong. Commands run from the repo
folder in a Terminal window (macOS gives Bluetooth permission to the terminal app, so use the same one each time).

## The afternoon before

1. **The code still passes:** `.venv/bin/python -m unittest discover -s tests -t .`
2. **A short rehearsal on the real laser and Spotify.** Midnight 15 minutes from now, so you see the room lights
   go off, the whole countdown and the lights come back:

   ```bash
   .venv/bin/python -u -m tools.night --send --spotify --console --rehearse 900
   ```

   Play Spotify through the party speakers (a Bluetooth amp is a second radio load next to the laser), so the
   countdown is rehearsed under the night's real conditions. Watch a song with a show land on the beat, skip to a
   song without one (the set list fills in), quit Spotify (the set list carries on). Then two things that can't
   be tested offline:
   - **Unplug the projector for 5 seconds** mid-song. Within a few seconds of it booting, the log says `link up`
     and the wall shows the song's look again (not the projector's own demo).
   - **Open the projector's phone app** and let it connect, then close it. The log shows `link problem` while the
     app holds the projector, and the night takes it back once the app lets go.

   Press Ctrl-C when done, then `.venv/bin/python -m tools.off` (Ctrl-C leaves the
   last look on the wall).
3. **The sound delay.** Play a song that has a show through the speakers you'll use on the night and run
   `.venv/bin/python -m tools.latency`. Bluetooth speakers and amplifiers add a lot (one measured 0.46 s); pass
   the result as `--audio-latency`. You can nudge it from the phone during the night.
4. **The Mac:**
   - plugged in, lid open;
   - Focus (Do Not Disturb) on, so no notification sound plays through the party speakers;
   - automatic macOS updates off;
   - Terminal set to ask before closing a window with something running;
   - optionally `sudo pmset -a disablesleep 1` (undo with `0` the next day).
5. **The projector:** close its phone app, or turn the phone's Bluetooth off (the projector takes one
   connection). Calibrated to the wall (`tools.calibrate`).
6. **Spotify:** the desktop app is signed in and plays through the party speakers. Mix and crossfade are fine.
7. **The phone:** open the console link the night prints, once (it remembers the key), and add it to the Home
   Screen.

## Start the night

```bash
.venv/bin/python -u -m tools.night --send --spotify --console --audio-latency 0.46
```

Start it any time before 18:00; started later, it joins the set list where it should be, the countdown
included. It keeps the Mac awake for as long as it runs. The log goes to `logs/night-*.log` and to the
console's Log tab.

If you run a second countdown display (another device counting to midnight), check it synced to internet time
a few minutes before midnight. (The Art Matrix panel's log says `clock: counting down from NTP` after 23:56; if
it doesn't, it counts on its own clock, which can run a second or two late.)

## When something goes wrong

| What you see | What to do |
|---|---|
| Anything unsafe or wrong on the wall | Hold **Hold to switch the laser off** on the phone for 1 s (or type `!`). It stays off through reconnects and restarts until **Switch the laser back on** (`r`). If the log says `PANIC NOT DELIVERED`, switch the projector off at the wall. |
| The DJ is playing, not Spotify | Nothing to do: the set list plays. Steer it with the energy buttons, Haze / Shapes / Logo, Scenes and Go big. |
| A song show is early or late | Nudge the sound delay on the phone: raise it if the laser is early. |
| Speeches | **Go dark**, then **Resume**. Hard cues (the countdown) still play. |
| `link problem` / `LINK DOWN` in the log | The night reconnects by itself and puts the current look back. If it keeps failing: is the projector on, and is a phone app connected to it? |
| The night crashed | It restarts itself where it was within a few seconds (`THE NIGHT CRASHED` in the log). If it doesn't come back, run the start command again: it rejoins at the right moment. |
| The phone says the Mac isn't answering | Same Wi-Fi? Is the Mac awake and the night still running in Terminal? |
| Room lights stayed off after midnight | **Lights back on** on the phone (it tries once more by itself after a minute), or `.venv/bin/python -m tools.govee on`. |
| **Apply changes** is refused | It says why: too close to the countdown, the laser is off or held, the lights are switching, or the changes don't build. The night carries on unchanged. |
| The log says `on battery` | Plug the Mac in: on battery it can still sleep. |

Inside the countdown (T-10:15 to T+5:52) only panic and resume work; everything else is refused, so nothing
can cut into it.

## Afterwards

The night switches the laser off at its end (05:01). If you stop it earlier, run
`.venv/bin/python -m tools.off`. If you used `disablesleep`, run `sudo pmset -a disablesleep 0`.
