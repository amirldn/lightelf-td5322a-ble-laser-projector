"""Measure how late the music reaches the room compared with Spotify's play position (the --audio-latency).

  1. Play a song that has a show and an MP3 here (e.g. Run, from 0:40 or so) in Spotify, through the speakers
     you'll use on the night, at party-ish volume.
  2. .venv/bin/python -m tools.latency            (listens for 8 s with the Mac's microphone, plays nothing)

It reads Spotify's position a few times, records the room, and slides the recording against our copy of the
song: where they line up is the delay. Bluetooth speakers and amplifiers are typically 0.1-0.3 s. macOS asks
once whether the terminal may use the microphone and control Spotify.
"""

from __future__ import annotations

import argparse
import statistics
import time

import numpy as np

from lightelf.spotify import SpotifyApp
from shows import songs

SR = 22050
HOP = 256
MAX_LAG = 1.0      # seconds searched either side


def onset_envelope(y: np.ndarray) -> np.ndarray:
    import librosa
    env = librosa.onset.onset_strength(y=y, sr=SR, hop_length=HOP, n_mels=64)
    env = env - env.mean()
    return env / (env.std() + 1e-9)


def record(seconds: float, device=None) -> tuple[np.ndarray, float]:
    """Mono mic audio and the wall-clock time of its first sample (from the audio clock, not when we asked)."""
    import sounddevice as sd
    chunks, first = [], []

    def callback(indata, frames, info, status):
        if not first:
            # stream clock -> wall clock at this instant; the buffer's first sample was taken at inputBufferAdcTime
            first.append(time.time() - (info.currentTime - info.inputBufferAdcTime))
        chunks.append(indata[:, 0].copy())

    with sd.InputStream(samplerate=SR, channels=1, device=device, callback=callback):
        time.sleep(seconds)
    return np.concatenate(chunks), first[0]


def measure(name: str | None, seconds: float, device=None) -> float:
    import librosa

    app = SpotifyApp()
    state = app.read()
    if not state.has_track or not state.playing:
        raise SystemExit(f"Spotify isn't playing anything ({state.status}). Start a song that has a show first.")
    library = songs.Library(log=lambda m: None)
    name = name or library.name_for(state)
    if name is None:
        raise SystemExit(f"{state.title} has no show here: play one that does (e.g. Run), or pass --song.")
    audio = songs.find_audio(songs.load(name).AUDIO)
    anchors = []
    for _ in range(5):
        s = app.read()
        anchors.append(s.sampled - s.position)    # wall time at which the song was at 0 s, by Spotify
        time.sleep(0.1)
    anchor = statistics.median(anchors)
    print(f"Spotify: {state.title}, at {state.position:.1f} s; listening for {seconds:.0f} s...")
    mic, t0 = record(seconds, device)
    after = app.read()
    drift = after.sampled - after.position - anchor
    print(f"Spotify's clock moved {drift * 1000:+.0f} ms against ours while listening")
    if not after.playing or after.track_id != state.track_id or abs(drift) > 0.25:
        raise SystemExit("The song was paused or moved while listening: try again without touching it.")
    start = t0 - anchor - MAX_LAG                 # song seconds at the mic's first sample, minus the search room
    song, _ = librosa.load(audio, sr=SR, mono=True, offset=max(0.0, start), duration=seconds + 2 * MAX_LAG)
    a, b = onset_envelope(mic), onset_envelope(song)
    lags = np.arange(0, len(b) - len(a))
    score = np.array([float(np.dot(a, b[k:k + len(a)])) for k in lags]) / len(a)
    k = int(np.argmax(score))
    if 0 < k < len(score) - 1:                    # parabolic peak for sub-frame precision
        y0, y1, y2 = score[k - 1], score[k], score[k + 1]
        k = k + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2)
    lag = MAX_LAG - (k * HOP / SR) + (max(0.0, start) - start)
    second = np.sort(score)[-int(0.2 * SR / HOP)] if len(score) > 50 else 0.0
    print(f"Match strength {score.max():.2f} (next best {second:.2f}; under ~0.3 means the mic barely heard it)")
    return lag


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--song", help="the show's name if Spotify's track isn't matched automatically")
    p.add_argument("--seconds", type=float, default=8.0)
    p.add_argument("--mic", help="input device name or number (default: the system's)")
    args = p.parse_args()
    device = int(args.mic) if args.mic and args.mic.isdigit() else args.mic
    lag = measure(args.song, args.seconds, device)
    print(f"\nThe music reaches the mic {lag * 1000:+.0f} ms after Spotify's position.")
    print(f"Use: --audio-latency {max(0.0, lag):.2f}")


if __name__ == "__main__":
    main()
