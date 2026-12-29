"""Hear the music in the room: its beat, how loud it is, and the moment it drops.

For songs with no show (tools/autopilot.py): the laser can't know what comes next, but it can follow what is playing.

  .venv/bin/python -m lightelf.ears                     # print what the Mac's microphone hears (Ctrl-C to stop)
  .venv/bin/python -m lightelf.ears music/run.mp3       # the same from a file, played (silently) in real time

Sound comes from ffmpeg (the Mac's current input device; macOS asks once whether the terminal may use the microphone).
Nothing is recorded: only the last few seconds of loudness and beat strength are kept, in memory, and no sound is
saved or sent anywhere.

`Tracker` does the listening and knows nothing about microphones: feed() it samples, read `heard`.
"""

from __future__ import annotations

import math
import subprocess
import threading
import time
from collections import deque
from dataclasses import dataclass

import numpy as np

RATE = 11025
HOP = 110                       # samples between frames: about 10 ms
WINDOW = 512
FPS = RATE / HOP
MEMORY = 8.0                    # seconds of beat strength the tempo is judged over
FIRST_GUESS = 4.0               # ...and the least it needs
THINK_EVERY = 0.5               # seconds between looks at the tempo
TEMPOS = np.arange(80.0, 180.0, 0.25)
SAME_TEMPO = 0.04               # closer than this: the same tempo, refined
AGREE = 3                       # guesses in a row that must agree before the tempo changes
SURE = 1.6                      # a tempo standing this far out of the rest is trusted
QUIET_DB = -62.0                # below this there is no music
DROP_RISE_DB = 6.0              # the bass comes back by this much: a drop
DROP_GAP = 5.0                  # seconds between drops, at least
MIC_DELAY = 0.10                # seconds from the sound to its samples arriving here (ffmpeg and the input's buffers)


@dataclass(frozen=True)
class Heard:
    """What the room sounds like now. Times are on the clock the listener was given."""
    at: float = -math.inf
    playing: bool = False
    level: float = 0.0          # 0 quiet .. 1 as loud as this music gets
    bpm: float = 0.0            # 0: no beat found
    beat_at: float = 0.0        # the time of one beat; the others are whole beats away
    sure: bool = False
    drop_at: float = -math.inf  # the last drop

    @property
    def beat(self) -> float:
        return 60.0 / self.bpm if self.bpm else 0.0

    def next_beat(self, t: float, every: int = 1) -> float:
        """The first beat at or after t; every=4: the first bar line, counted from the last drop."""
        step = self.beat * every
        start = self.beat_at
        if every > 1 and self.drop_at > -math.inf:
            start += round((self.drop_at - self.beat_at) / self.beat) * self.beat
        return start + math.ceil((t - start) / step - 1e-6) * step


def _db(power: float) -> float:
    return 10.0 * math.log10(power + 1e-12)


class Tracker:
    """feed(samples, end): mono floats at RATE whose last one sounded at `end`. on_event(name): "drop", "music"
    (sound after silence) or "silence", called from whichever thread feeds it."""

    def __init__(self, on_event=lambda name: None) -> None:
        self.on_event = on_event
        self.heard = Heard()
        self._rest = np.zeros(0, np.float32)
        self._hann = np.hanning(WINDOW).astype(np.float32)
        freqs = np.fft.rfftfreq(WINDOW, 1 / RATE)
        edges = np.geomspace(40, 5000, 25)
        self._bands = [np.flatnonzero((freqs >= a) & (freqs < b)) for a, b in zip(edges, edges[1:])]
        self._bands = [b for b in self._bands if len(b)]
        # the kick carries the beat; a hi-hat between the beats must not
        self._weight = np.array([2.0 if freqs[b[0]] < 200 else 1.0 for b in self._bands])
        self._low = freqs < 160
        self._before = None
        size = int(MEMORY * FPS)
        self._flux: deque = deque(maxlen=size)
        self._bass: deque = deque(maxlen=int(3.5 * FPS))
        self._power: deque = deque(maxlen=int(2.0 * FPS))
        self._top = QUIET_DB + 12
        self._silent_for = math.inf
        self._think_in = 0
        self._rival: list[float] = []
        self._sure = False
        self._bpm = self._beat_at = 0.0
        self._drop_at = -math.inf
        k = np.arange(size) / FPS
        turns = np.outer(TEMPOS / 60, k)
        self._waves = [np.exp(-2j * np.pi * n * turns).astype(np.complex64) for n in (1, 2, 4)]
        self._prior = np.exp(-0.5 * (np.log2(TEMPOS / 124) / 0.6) ** 2)

    def feed(self, samples: np.ndarray, end: float) -> None:
        data = np.concatenate([self._rest, samples.astype(np.float32)])
        count = max(0, (len(data) - WINDOW) // HOP + 1)
        for i in range(count):
            chunk = data[i * HOP:i * HOP + WINDOW]
            self._frame(chunk, end - (len(data) - i * HOP - WINDOW / 2) / RATE)
        self._rest = data[count * HOP:]

    def _frame(self, chunk: np.ndarray, t: float) -> None:
        spectrum = np.abs(np.fft.rfft(chunk * self._hann)) / WINDOW
        power = spectrum ** 2
        bands = np.log1p(2000 * np.array([spectrum[b].mean() for b in self._bands]))
        rise = 0.0 if self._before is None else float((self._weight * np.maximum(0, bands - self._before)).sum())
        self._before = bands
        self._flux.append(rise)
        self._bass.append(float(power[self._low].sum()))
        self._power.append(float((chunk ** 2).mean()))
        self._loudness(t)
        self._find_drop(t)
        self._think_in -= 1
        if self._think_in <= 0:
            self._think_in = int(THINK_EVERY * FPS)
            if self.heard.playing and len(self._flux) >= FIRST_GUESS * FPS:
                self._find_beat(t)
            self._publish(t)

    # -- loudness -----------------------------------------------------------------------------------------------

    def _loudness(self, t: float) -> None:
        recent = list(self._power)[-int(0.5 * FPS):]
        now = _db(sum(recent) / len(recent))
        self._silent_for = self._silent_for + 1 / FPS if now < max(QUIET_DB, self._top - 40) else 0.0
        if self._silent_for == 0:
            self._top = max(now, self._top - 0.05 / FPS, QUIET_DB + 12)     # as loud as it gets, slowly forgotten
        playing = self._silent_for < 1.5
        if playing != self.heard.playing:
            if playing:
                self._flux.clear()                      # a new song owes the last one no tempo
                self._rival, self._sure, self._bpm = [], False, 0.0
                self._drop_at = -math.inf
            self._publish(t, playing)
            self.on_event("music" if playing else "silence")

    def _level(self) -> float:
        """The last two seconds against the loudest this music has been: 10 dB down is as quiet as it counts."""
        if not self._power:
            return 0.0
        return min(1.0, max(0.0, 1 + (_db(sum(self._power) / len(self._power)) - self._top + 1.5) / 10))

    def _find_drop(self, t: float) -> None:
        n = int(0.4 * FPS)
        if len(self._bass) < self._bass.maxlen or t - self._drop_at < DROP_GAP or not self.heard.playing:
            return
        if self._think_in % 5:                          # every 50 ms is often enough
            return
        bass = np.fromiter(self._bass, float)
        after, before = _db(bass[-n:].mean()), _db(bass[:-n].mean())
        recent = _db(sum(list(self._power)[-n:]) / n)
        if after - before > DROP_RISE_DB and recent > self._top - 3.5:
            recent_bass = bass[-int(0.8 * FPS):]                # it began where the bass first came up
            began = int(np.argmax(recent_bass > 0.3 * recent_bass.max()))
            self._drop_at = t - (len(recent_bass) - 1 - began) / FPS
            self._publish(t)
            self.on_event("drop")

    # -- the beat -----------------------------------------------------------------------------------------------

    def _find_beat(self, t: float) -> None:
        flux = np.fromiter(self._flux, float)
        smooth = np.convolve(flux, np.ones(41) / 41, "same")
        flux = np.maximum(0, flux - smooth)
        n = len(flux)
        spectra = [np.abs(w[:, :n] @ flux) for w in self._waves]
        score = (spectra[0] + 0.6 * spectra[1] + 0.3 * spectra[2]) * self._prior
        best = int(np.argmax(score))
        strength = float(score[best] / (np.median(score) + 1e-9))
        bpm = float(TEMPOS[best])
        if 0 < best < len(TEMPOS) - 1:                  # between two steps of the search
            a, b, c = score[best - 1:best + 2]
            if (curve := a - 2 * b + c) < 0:
                bpm += 0.25 * 0.5 * (a - c) / curve
        self._sure = strength > SURE
        if not self._sure:
            return
        if self._bpm and abs(bpm / self._bpm - 1) < SAME_TEMPO:
            self._rival = []
            self._bpm += 0.3 * (bpm - self._bpm)
            fresh = False
        else:
            self._rival = [r for r in self._rival if abs(r / bpm - 1) < SAME_TEMPO] + [bpm]
            if self._bpm and len(self._rival) < AGREE:
                return
            self._bpm, self._rival, fresh = bpm, [], True
        phase = self._phase(flux, 60 / self._bpm)
        found = t - (n - 1 - phase * FPS) / FPS         # one beat, by this window
        beat = 60 / self._bpm
        if fresh or not self._beat_at:
            self._beat_at = found
        else:
            off = (found - self._beat_at + beat / 2) % beat - beat / 2
            held = self._beat_at + round((t - self._beat_at) / beat) * beat
            self._beat_at = held + (0.4 * off if abs(off) < 0.2 * beat else off)

    @staticmethod
    def _phase(flux: np.ndarray, beat: float) -> float:
        """Seconds from the window's start to a beat: where the strength piles up, the newest counting most."""
        t = np.arange(len(flux)) / FPS
        bins = 48
        # counted back from the newest frame, so a slightly wrong tempo costs least where it matters
        back = ((t[-1] - t) / beat) % 1
        pile = np.bincount((back * bins).astype(int) % bins, flux * np.exp((t - t[-1]) / 4), bins)
        pile = sum(np.roll(pile, k) * w for k, w in ((-2, .25), (-1, .7), (0, 1), (1, .7), (2, .25)))
        return t[-1] - (int(np.argmax(pile)) + 0.5) / bins * beat

    def _publish(self, t: float, playing: bool | None = None) -> None:
        playing = self.heard.playing if playing is None else playing
        self.heard = Heard(t, playing, self._level() if playing else 0.0, self._bpm, self._beat_at,
                           self._sure and self._bpm > 0, self._drop_at)


class Ears:
    """ffmpeg -> Tracker, in a thread. source: None for the Mac's microphone, or a sound file played in real time.
    now: the clock Heard's times are on."""

    def __init__(self, source=None, *, now=time.monotonic, delay: float | None = None, on_event=lambda name: None,
                 log=print) -> None:
        self.source, self.now, self.log = source, now, log
        self.delay = (0.0 if source else MIC_DELAY) if delay is None else delay
        self.tracker = Tracker(on_event)
        self.process = None
        self.stopped = False
        self.started = math.inf                         # when the first sample sounded, on `now`

    @property
    def heard(self) -> Heard:
        return self.tracker.heard

    def command(self) -> list[str]:
        # nobuffer: less delay on a live input; on a file it would throw the first second away
        given = (["-re", "-i", str(self.source)] if self.source
                 else ["-fflags", "nobuffer", "-f", "avfoundation", "-i", ":default"])
        return ["ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", *given, "-vn", "-ac", "1", "-ar", str(RATE),
                "-f", "f32le", "-flush_packets", "1", "pipe:1"]

    def start(self) -> None:
        self.process = subprocess.Popen(self.command(), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        threading.Thread(target=self._read, daemon=True).start()

    def _read(self) -> None:
        block = RATE // 50 * 4                          # 20 ms
        count = 0
        while data := self.process.stdout.read(block):
            samples = np.frombuffer(data[:len(data) // 4 * 4], np.float32)
            count += len(samples)
            # Chunks arrive late, never early, so the earliest arrival says when the first sample was. It may creep
            # up a little, since no two clocks agree.
            self.started = min(self.started + 2e-6, self.now() - count / RATE)
            try:
                self.tracker.feed(samples, self.started + count / RATE - self.delay)
            except Exception as error:                  # hearing is a nicety: it must never end the show
                self.log(f"ears     stopped listening: {error!r}")
                break
        self.tracker.heard = Heard()
        if not self.stopped and not self.source:
            why = self.process.stderr.read().decode(errors="replace").strip().splitlines()
            self.log("!!!!! NOT LISTENING: no sound from the microphone"
                     + (f" ({why[-1][:160]})" if why else "") + ". Allow it in System Settings > Privacy & Security > "
                     "Microphone for this terminal, then start again. Songs with a show still play.")

    def stop(self) -> None:
        self.stopped = True
        if self.process is not None and self.process.poll() is None:
            self.process.terminate()


def main() -> None:
    import sys

    ears = Ears(sys.argv[1] if len(sys.argv) > 1 else None, on_event=lambda name: print(f"          *** {name}"))
    ears.start()
    try:
        while ears.process.poll() is None:
            time.sleep(0.5)
            h = ears.heard
            beat = f"{h.bpm:5.1f} BPM{'' if h.sure else ' ?'}" if h.bpm else "no beat yet"
            print(f"{'#' * round(20 * h.level):20} {beat}" if h.playing else "silence", flush=True)
    except KeyboardInterrupt:
        pass
    finally:
        ears.stop()


if __name__ == "__main__":
    main()
