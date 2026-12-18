"""Measure a song's beat grid and energy map, to write a laser show against it (see shows/delilah.py).

  .venv/bin/pip install librosa                 # once (analysis only; shows don't need it)
  .venv/bin/python -u -m tools.beatgrid music/delilah.mp3

Prints the tempo and the time of the first beat (fitted to the kick drum, not just librosa's tracker, which can
be off by a BPM or two), then one line per bar: its start time and how loud the bass / mids / highs are, so the
drops, breakdowns and builds stand out. Drops tell you which beat of four is the downbeat.
"""

from __future__ import annotations

import argparse

import numpy as np


def kick_flux(y, sr, hop=128):
    import librosa
    spec = np.abs(librosa.stft(y, n_fft=1024, hop_length=hop))
    freqs = librosa.fft_frequencies(sr=sr, n_fft=1024)
    flux = np.concatenate([[0], np.maximum(0, np.diff(spec[freqs < 150], axis=1)).sum(0)])
    return flux / flux.max(), hop / sr


def fit_grid(flux, dt, lo: float, hi: float, t0=20.0, t1=None):
    """(bpm, phase): the beat grid whose beats sit on the most bass onsets."""
    t1 = t1 or len(flux) * dt - 5

    def score(bpm, phase):
        ts = np.arange(phase, t1, 60 / bpm)
        ts = ts[ts > t0]
        return flux[(ts / dt).astype(int)].mean()

    best = max(((score(b, p), b, p) for b in np.arange(lo, hi, 0.02) for p in np.arange(0, 60 / b, 0.01)))
    _, bpm, phase = best
    fine = max(((score(b, p), b, p) for b in np.arange(bpm - 0.03, bpm + 0.03, 0.002)
                for p in np.arange(phase - 0.01, phase + 0.01, 0.001)))
    return fine[1], fine[2]


def main() -> None:
    import librosa
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("song")
    p.add_argument("--bpm", type=float, help="rough tempo if librosa's guess is off (searched +-4 BPM)")
    a = p.parse_args()
    y, sr = librosa.load(a.song, sr=22050, mono=True)
    flux, dt = kick_flux(y, sr)
    rough = a.bpm or float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0])
    bpm, phase = fit_grid(flux, dt, rough - 4, rough + 4)
    beat = 60 / bpm
    print(f"{len(y) / sr:.1f} s   {bpm:.3f} BPM   beat {beat:.5f} s   first beat {phase:.3f} s\n")
    spec = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))
    f = librosa.fft_frequencies(sr=sr, n_fft=2048)
    t = librosa.frames_to_time(np.arange(spec.shape[1]), sr=sr, hop_length=512)
    bands = [spec[f < 150].mean(0), spec[(f >= 150) & (f < 2000)].mean(0), spec[f >= 4000].mean(0)]
    bands = [b / b.max() for b in bands]
    print("beat#   time    bass  mids  highs")
    for n in range(0, int((len(y) / sr - phase) / beat), 4):
        s = phase + n * beat
        m = (t >= s) & (t < s + 4 * beat)
        lo, mid, hi = (b[m].mean() for b in bands)
        print(f"{n:5d} {s:7.2f}   {lo:4.2f}  {mid:4.2f}  {hi:4.2f}  {'#' * int(lo * 40)}")


if __name__ == "__main__":
    main()
