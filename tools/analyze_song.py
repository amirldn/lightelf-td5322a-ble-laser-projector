"""Analyse a song for a lite laser show (shows/lite.py): its beat grid, sections, drops, risers and vocal phrases.

  .venv/bin/python -u -m tools.analyze_song music/run.mp3             # -> music/analysis/run.json (+ run.png)
  .venv/bin/python -u -m tools.analyze_song music/run.mp3 --bpm 135   # if the tempo guess is off by a lot
  .venv/bin/python -u -m tools.analyze_song music/run.mp3 --shift 1   # if bar one is a beat late (--shift -1: early)

What it measures, and how:

  tempo      the grid whose beats sit on the most kick-drum onsets (tools/beatgrid.py), started from librosa's
             guess folded into 90-180 BPM (so drum and bass reads as ~174, not 87) and checked against its
             2:3 / 3:4 relatives. Good to a few thousandths of a BPM on a steady track.
  bar one    the beat of four on which the song's big changes land: energy steps at drops and breakdowns fall on
             downbeats. BAR0 is the first downbeat at or after 0 s; bar n starts at BAR0 + n bars.
  energy     per bar: loudness, bass, highs and how busy the drums are, each against the song's own loud parts.
  drops      the bars where the low end comes in hard and stays: the biggest rises in bass and loudness.
  sections   cut at the drops and at the other big steps in energy, then named: intro, build (the phrase that
             runs into a drop), drop, break (a quiet stretch), outro. `riser` is how many bars before each drop
             the noise is climbing.
  vocals     phrases of singing: the harmonic part of the song (HPSS), band-passed to the voice, per half beat. A
             phrase starts where that steps up from what came before. Trustworthy in sparse parts; inside a
             drop synths fill the same band (each phrase carries `clear`).

The JSON and the diagnostic picture go to music/analysis/, which git ignores (they describe a private file).
Read the report and look at the picture before trusting a show built on it: a wrong downbeat or a missed drop
is obvious there. `shows.lite.synthetic` builds the same structure from a description of a song (the tests).
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from tools.beatgrid import fit_grid, kick_flux

ROOT = Path(__file__).resolve().parent.parent
ANALYSIS_DIR = ROOT / "music" / "analysis"
VERSION = 3
TEMPO_RANGE = (90.0, 180.0)            # a guess outside it is doubled or halved into it
USUAL_TEMPOS = ((122, 146), (164, 180))  # house and garage; jungle and drum and bass (--bpm overrules all of this)
VOICE_BAND = (350.0, 2500.0)
PHRASE = 8                             # bars in a phrase


def analysis_path(slug: str) -> Path:
    return ANALYSIS_DIR / f"{slug}.json"


def load(slug: str) -> dict | None:
    """The cached analysis of music/<slug>.mp3, or None if there is none (or it is from an older version)."""
    path = analysis_path(slug)
    if not path.is_file():
        return None
    data = json.loads(path.read_text())
    return data if data.get("version") == VERSION else None


# --- the grid ----------------------------------------------------------------------------------------------

def fold(bpm: float, lo: float = TEMPO_RANGE[0], hi: float = TEMPO_RANGE[1]) -> float:
    while bpm < lo:
        bpm *= 2
    while bpm >= hi:
        bpm /= 2
    return bpm


def broad_flux(y, sr, hop=128):
    """Onset strength over the whole spectrum (log magnitudes, so a snare counts as much as a kick)."""
    import librosa
    spec = np.log1p(10 * np.abs(librosa.stft(y, n_fft=1024, hop_length=hop)))
    flux = np.concatenate([[0], np.maximum(0, np.diff(spec, axis=1)).sum(0)])
    return flux / flux.max()


def grid_score(flux, dt, bpm: float, phase: float, t0: float, t1: float, div: int = 1) -> float:
    """The mean onset strength on a grid's beats (div=2: its beats and off-beats)."""
    ts = np.arange(phase, t1, 60 / bpm / div)
    ts = ts[ts > t0]
    return float(flux[(ts / dt).astype(int)].mean()) if len(ts) else 0.0


def tempo_and_phase(y, sr, bpm: float | None = None, log=print) -> tuple[float, float, dict]:
    """(bpm, time of a beat, notes). The kick decides; the drums as a whole settle which relative of the tempo
    it is and, where the kick is not on every beat (two-step, drum and bass), which half of the beat."""
    import librosa
    duration = len(y) / sr
    low, dt = kick_flux(y, sr)
    broad = broad_flux(y, sr)
    t0, t1 = min(20.0, duration * 0.1), duration - 5
    if bpm is None:
        guess = float(np.atleast_1d(librosa.beat.beat_track(y=y, sr=sr)[0])[0])
        rough = fold(guess)
    else:
        guess = rough = bpm
    drums = 0.5 * low + 0.5 * broad
    fits = {}
    for ratio in ((1,) if bpm else (1, 2 / 3, 3 / 2, 3 / 4, 4 / 3)):
        cand = rough * ratio
        if not TEMPO_RANGE[0] <= cand < TEMPO_RANGE[1]:
            continue
        b, p = fit_grid(low, dt, cand - 4, cand + 4, t0=t0, t1=t1)
        # how well the kit as a whole sits on this grid's beats and off-beats: a wrong relative of the tempo
        # catches one true beat in two or three and its off-beats fall between the hats, so it scores well
        # under the real one (on the beats alone a drum and bass break, with little on beat 3, does not tell)
        # ... and dance music lives at a few tempos: between two relatives, the one in a usual range is likelier
        usual = 1.15 if any(lo <= b <= hi for lo, hi in USUAL_TEMPOS) else 1.0
        fits[ratio] = ((grid_score(drums, dt, b, p, t0, t1) + grid_score(drums, dt, b, p, t0, t1, div=2)) / 2 * usual, b, p)
    _, best_bpm, phase = max(fits.values())
    if 1 in fits and fits[1][0] >= 0.85 * max(f[0] for f in fits.values()):      # the plain guess unless clearly beaten
        _, best_bpm, phase = fits[1]
    beat = 60 / best_bpm
    # the kick may sit on the off-beat of a broken rhythm: take the half the whole kit agrees with
    here = grid_score(broad, dt, best_bpm, phase, t0, t1) + grid_score(low, dt, best_bpm, phase, t0, t1)
    there = grid_score(broad, dt, best_bpm, phase + beat / 2, t0, t1) + grid_score(low, dt, best_bpm, phase + beat / 2, t0, t1)
    if there > 1.03 * here:
        phase += beat / 2
    phase %= beat
    notes = {"librosa_guess": round(guess, 2), "half_beat": [round(here, 4), round(there, 4)], "candidates": {f"{k:.3g}": [round(v[1], 3), round(v[0], 4)] for k, v in fits.items()}}
    return float(best_bpm), float(phase), notes


# --- per-beat and per-bar measurements ------------------------------------------------------------------------

def _bands(y, sr):
    """Spectrogram bands over time: (times, {name: energy})."""
    import librosa
    spec = np.abs(librosa.stft(y, n_fft=2048, hop_length=512))
    f = librosa.fft_frequencies(sr=sr, n_fft=2048)
    t = librosa.frames_to_time(np.arange(spec.shape[1]), sr=sr, hop_length=512)
    power = spec ** 2
    return t, {"bass": power[f < 150].sum(0), "mid": power[(f >= 150) & (f < 2000)].sum(0),
               "high": power[f >= 4000].sum(0), "loud": power.sum(0)}


def _per(times, values, edges):
    """Mean of `values` between each pair of `edges` (seconds)."""
    idx = np.searchsorted(times, edges)
    return np.array([values[a:b].mean() if b > a else 0.0 for a, b in zip(idx, idx[1:])])


def _norm(v):
    """Against the song's own loud parts (its 95th percentile), as 0..1 on a square-root (amplitude) scale."""
    top = np.percentile(v, 95) or 1.0
    return np.clip(np.sqrt(v / top), 0, 1.5)


def _energy(bass, loud, high, busy):
    return 0.45 * bass + 0.3 * loud + 0.1 * high + 0.15 * busy


def downbeat(half_beat_energy: np.ndarray, top: int = 12) -> tuple[int, list[float]]:
    """Which beat of four the bars start on: the one the song's big steps in energy land on (drops, breakdowns,
    the bass cutting out). half_beat_energy: per HALF beat from the grid's first beat. A step found on an
    off-beat counts for the beat after it: a bass line that comes in half a beat early is pushing the downbeat,
    which is common, and nothing waits half a beat after it. Returns (beat 0-3, the score of each)."""
    e, n = half_beat_energy, len(half_beat_energy)
    steps = np.zeros(n)
    for h in range(8, n - 8):
        steps[h] = abs(e[h:h + 8].mean() - e[h - 8:h].mean()) + 0.5 * abs(e[h:h + 2].mean() - e[h - 2:h].mean())
    peaks = sorted(((steps[h], h) for h in range(8, n - 8) if steps[h] > 0 and steps[h] == steps[h - 3:h + 4].max()), reverse=True)
    scores = [0.0] * 4
    for value, h in peaks[:top]:
        scores[((h + 1) // 2) % 4] += float(value)
    return int(np.argmax(scores)), scores


def measure(y, sr, bpm: float, bar0: float) -> dict:
    """Per-bar energy (bass, loud, high, busy, energy: lists from bar 0) on the grid."""
    duration = len(y) / sr
    bar = 240 / bpm
    bars = int((duration - bar0) / bar)
    edges = bar0 + bar * np.arange(bars + 1)
    t, bands = _bands(y, sr)
    broad = broad_flux(y, sr)
    tb = np.arange(len(broad)) * 128 / sr
    out = {k: _norm(_per(t, v, edges)) for k, v in bands.items()}
    out["busy"] = _norm(_per(tb, broad, edges) ** 2)
    out["energy"] = _energy(out["bass"], out["loud"], out["high"], out["busy"])
    return {k: [round(float(x), 3) for x in v] for k, v in out.items()} | {"bars": bars}


# --- drops and sections -----------------------------------------------------------------------------------------

def find_drops(m: dict, least_gap: int = 8) -> list[dict]:
    """Bars where the low end comes in hard and stays in. Each: bar, rise (how big the step is), level (the energy
    of the eight bars after it)."""
    e, bass, n = np.array(m["energy"]), np.array(m["bass"]), m["bars"]
    found = []
    for b in range(2, n - 3):
        after, before = e[b:b + 4].mean(), e[max(0, b - 2):b].mean()
        low_after, low_before = bass[b:b + 4].mean(), bass[max(0, b - 2):b].mean()
        rise = 0.5 * (after - before) + 0.5 * (low_after - low_before)
        if rise > 0.22 and after > 0.62 and low_after > 0.6 and bass[b] > 0.55:
            found.append({"bar": b, "rise": round(float(rise), 3), "level": round(float(e[b:b + 8].mean()), 3)})
    found.sort(key=lambda d: -d["rise"])
    kept: list[dict] = []
    for d in found:                                  # the biggest step in each neighbourhood
        if all(abs(d["bar"] - k["bar"]) >= least_gap for k in kept):
            kept.append(d)
    kept.sort(key=lambda d: d["bar"])
    return kept


def find_sections(m: dict, drops: list[dict]) -> list[dict]:
    """The song as sections [{bar, bars, label, energy (1-5), level}]: cut at the drops and where the energy
    steps down out of one, named by what they are."""
    e, n = np.array(m["energy"]), m["bars"]
    high = np.array(e) > 0.6
    cuts = {0, n}
    spans = []                                        # (first bar, end) of each drop's loud stretch
    for d in drops:
        b = d["bar"]
        end = b + 4
        while end < n and (e[end:end + 2].mean() > 0.55 or e[end:end + 4].mean() > 0.6):
            end += 1
        later = [x["bar"] for x in drops if x["bar"] > b]
        if later:
            end = min(end, later[0])
        spans.append((b, end))
        cuts |= {b, end}
    order = sorted(cuts)
    sections = []
    for a, b in zip(order, order[1:]):
        if b <= a:
            continue
        level = float(e[a:b].mean())
        if any(s <= a < t for s, t in spans):
            label = "drop"
        elif any(d["bar"] == b for d in drops):
            label = "build"
        elif not any(d["bar"] < a for d in drops):
            label = "intro"
        elif not any(d["bar"] >= b for d in drops):
            label = "outro"
        else:
            label = "break"
        sections.append({"bar": int(a), "bars": int(b - a), "label": label, "level": round(level, 3)})
    # a long run into a drop is a quiet part and then a build: the build is its last phrase (or two)
    out = []
    for s in sections:
        if s["label"] == "build" and s["bars"] > 2 * PHRASE:
            first = s["bar"]
            cut = first + s["bars"] - PHRASE
            # the build starts where the energy starts climbing, on a phrase line counted back from the drop
            while cut - PHRASE > first and e[cut - PHRASE:cut].mean() > 1.25 * e[first:cut - PHRASE].mean() and (first + s["bars"] - cut) < 2 * PHRASE:
                cut -= PHRASE
            head = "intro" if not out or all(o["label"] == "intro" for o in out) else "break"
            out.append({"bar": first, "bars": cut - first, "label": head, "level": round(float(e[first:cut].mean()), 3)})
            out.append({"bar": cut, "bars": first + s["bars"] - cut, "label": "build", "level": round(float(e[cut:first + s["bars"]].mean()), 3)})
        else:
            out.append(s)
    if out and out[-1]["label"] == "drop" and out[-1]["bars"] > PHRASE:        # a song that ends loud still gets an outro
        tail = max(2, min(PHRASE, out[-1]["bars"] // 3))
        last = out[-1]
        out[-1] = {**last, "bars": last["bars"] - tail}
        out.append({"bar": last["bar"] + last["bars"] - tail, "bars": tail, "label": "outro",
                    "level": round(float(e[n - tail:n].mean()), 3)})
    for s in out:
        s["energy"] = {"drop": 5, "build": 3, "break": 2, "intro": 2, "outro": 2}[s["label"]]
        if s["label"] == "drop" and s["level"] < 0.75 * max(x["level"] for x in out if x["label"] == "drop"):
            s["energy"] = 4
        if s["label"] in ("break", "intro", "outro") and s["level"] < 0.3:
            s["energy"] = 1
    return out


def find_risers(m: dict, drops: list[dict]) -> None:
    """How many bars before each drop the build-up noise is climbing (2 or 4), set on the drop as `riser`; and
    `gap`: True where the bar before the drop drops its bass out (the classic hole before the hit)."""
    high, busy, bass = np.array(m["high"]), np.array(m["busy"]), np.array(m["bass"])
    for d in drops:
        b = d["bar"]
        lift = high + busy
        climbing = b >= 4 and lift[b - 2:b].mean() > 1.1 * lift[b - 4:b - 2].mean()
        d["riser"] = 4 if climbing and b >= 8 and lift[b - 4:b - 2].mean() > 1.05 * lift[b - 8:b - 4].mean() else 2
        d["gap"] = bool(bass[b - 1] < 0.6 * bass[b:b + 2].mean())


# --- the voice ---------------------------------------------------------------------------------------------------

def find_vocals(y, sr, bpm: float, bar0: float, sections: list[dict]) -> list[dict]:
    """Sung phrases [{t, bar, beat, beats, strength, clear}]: where the harmonic energy in the voice band steps
    up out of a gap, per quarter beat on the grid, the onset then placed by the frames themselves. strength
    (0-1): how big the step is. clear: outside the drops (inside, synths fill the band and an onset is only a
    hint). A stab of synth in the same band reads as a phrase too: the measure is a proxy, not a transcription."""
    import librosa
    hop = 256
    spec = np.abs(librosa.stft(y, n_fft=2048, hop_length=hop))
    harmonic, _ = librosa.decompose.hpss(spec, kernel_size=(31, 31))
    f = librosa.fft_frequencies(sr=sr, n_fft=2048)
    voice = (harmonic[(f >= VOICE_BAND[0]) & (f < VOICE_BAND[1])] ** 2).sum(0)
    t = librosa.frames_to_time(np.arange(len(voice)), sr=sr, hop_length=hop)
    beat = 60 / bpm
    q = beat / 4
    count = int((len(y) / sr - bar0) / q)
    edges = bar0 + q * np.arange(count + 1)
    top = np.percentile(_per(t, voice, edges), 95) or 1.0
    v = _per(t, voice, edges) / top
    voice = voice / top

    def label_at(bar_):
        return next((s["label"] for s in sections if s["bar"] <= bar_ < s["bar"] + s["bars"]), "intro")

    phrases, i = [], 3
    while i < count - 1:
        before = max(v[i - 3:i].mean(), 0.01)                       # the three quarters of a beat before
        level = max(v[i], v[i + 1])
        if level > 0.2 and level > 3.0 * before:
            j, peak, quiet = i + 1, level, 0
            while j < count and quiet < 3 and j - i < 64:
                peak = max(peak, v[j])
                quiet = quiet + 1 if v[j] < 0.25 * peak else 0
                j += 1
            j -= quiet
            a, b = np.searchsorted(t, [edges[i] - q, edges[i] + q])   # the frame it starts on, within a quarter beat
            window = voice[a:b]
            onset = float(t[a + int(np.argmax(window > 0.3 * level))]) if b > a and (window > 0.3 * level).any() else float(edges[i])
            at_bar = round((onset - bar0) / beat, 2) / 4
            phrases.append({"t": round(onset, 3), "bar": int(math.floor(at_bar)), "beat": round((at_bar % 1) * 4, 2),
                            "beats": round((j - i) / 4, 2), "strength": round(float(min(1.0, (level / before - 1) / 12)), 3),
                            "clear": label_at(math.floor(at_bar)) != "drop"})
            i = max(j, i + 2)
        else:
            i += 1
    return phrases


# --- the whole analysis --------------------------------------------------------------------------------------------

def structure(m: dict) -> tuple[list[dict], list[dict]]:
    """(sections, drops) from per-bar measurements; the drop with the most behind it is marked `biggest` (the
    later one when two are within 3%: a song saves its best for last)."""
    drops = find_drops(m)
    find_risers(m, drops)
    sections = find_sections(m, drops)
    bass = np.array(m["bass"])
    for d in drops:               # a drop out of a build, or the same drop coming back after a bar's hole
        d["main"] = bool(d["bar"] < 4 or bass[d["bar"] - 4:d["bar"] - 1].mean() < 0.5)      # (the last bar may hold a pickup)
    if drops:
        top = max(d["level"] for d in drops)
        main = [d for d in drops if d["main"]] or drops
        top = max(d["level"] for d in main)
        biggest = [d for d in main if d["level"] >= 0.97 * top][-1]
        for d in drops:
            d["biggest"] = d is biggest
    return sections, drops


def analyze(path: Path, bpm: float | None = None, shift: int = 0, log=print) -> dict:
    import librosa
    y, sr = librosa.load(path, sr=22050, mono=True)
    duration = len(y) / sr
    bpm, phase, notes = tempo_and_phase(y, sr, bpm)
    beat = 60 / bpm
    t, bands = _bands(y, sr)
    edges = phase + beat / 2 * np.arange(int((duration - phase) / (beat / 2)) + 1)
    p, scores = downbeat(_energy(_norm(_per(t, bands["bass"], edges)), _norm(_per(t, bands["loud"], edges)),
                                 _norm(_per(t, bands["high"], edges)), 0))
    bar0 = (phase + (p + shift) * beat) % (4 * beat)
    m = measure(y, sr, bpm, bar0)
    sections, drops = structure(m)
    vocals = find_vocals(y, sr, bpm, bar0, sections)
    for d in drops:
        d["t"] = round(bar0 + d["bar"] * 4 * beat, 3)
    return {"version": VERSION, "slug": path.stem, "duration": round(duration, 3), "bpm": round(bpm, 3), "bar0": round(bar0, 3),
            "bars": m["bars"], "sections": sections, "drops": drops, "vocals": vocals,
            "per_bar": {k: m[k] for k in ("energy", "bass", "loud", "high", "busy")},
            "notes": notes | {"downbeat_scores": [round(s, 3) for s in scores], "shift": shift}}


def analysis_from_grid(*args, **kwargs) -> dict:
    """An analysis made by hand rather than measured: see shows.lite.synthetic (it lives there so that building
    a show from one needs no numpy)."""
    from shows.lite import synthetic
    return synthetic(*args, **kwargs)


# --- the report and the picture ---------------------------------------------------------------------------------------

def report(a: dict) -> str:
    bar = 240 / a["bpm"]
    lines = [f"{a['slug']}: {a['duration']:.1f} s   {a['bpm']:.3f} BPM   bar {bar:.4f} s   BAR0 {a['bar0']:.3f} s   {a['bars']} bars",
             "", "  bar   time   bars  section  energy  level"]
    for s in a["sections"]:
        t = a["bar0"] + s["bar"] * bar
        lines.append(f"  {s['bar']:3d}  {t:6.1f}   {s['bars']:3d}   {s['label']:7s}  {s['energy']}      {s['level']:.2f}  {'#' * int(s['level'] * 30)}")
    lines.append("")
    for d in a["drops"]:
        lines.append(f"  drop at bar {d['bar']:3d} ({d['t']:7.2f} s)  rise {d['rise']:.2f}  level {d['level']:.2f}  riser {d['riser']} bars"
                     f"{'  bass gap before' if d['gap'] else ''}{'' if d['main'] else '  (the drop coming back)'}{'  <- the biggest' if d.get('biggest') else ''}")
    clear = [v for v in a["vocals"] if v["clear"]]
    lines.append(f"\n  {len(a['vocals'])} vocal phrases ({len(clear)} outside the drops)")
    row = []
    for v in a["vocals"]:
        row.append(f"{v['bar']}.{v['beat']:.1f}{'' if v['clear'] else '?'}")
    for i in range(0, len(row), 14):
        lines.append("    " + "  ".join(row[i:i + 14]))
    lines.append("\n  per bar (bass):")
    e = a["per_bar"]["bass"]
    for i in range(0, len(e), 8):
        lines.append(f"    {i:3d}  " + " ".join("▁▂▃▄▅▆▇█"[min(7, int(x * 7.99))] * 2 for x in e[i:i + 8]))
    return "\n".join(lines)


def picture(a: dict, out: Path) -> Path:
    """The energy curve with the sections, drops and vocal phrases marked: a look tells you if the analysis is right."""
    from PIL import Image, ImageDraw
    n = a["bars"]
    step = max(4, min(12, 1500 // max(1, n)))
    w, h, left, top = n * step + 80, 420, 50, 60
    img = Image.new("RGB", (w, h), (12, 12, 18))
    d = ImageDraw.Draw(img)
    colours = {"intro": (40, 60, 90), "build": (90, 80, 30), "drop": (110, 30, 50), "break": (30, 70, 70), "outro": (50, 50, 70)}
    x = lambda b: left + b * step
    plot = 250
    for s in a["sections"]:
        d.rectangle([x(s["bar"]), top, x(s["bar"] + s["bars"]) - 1, top + plot], fill=colours[s["label"]])
        d.text((x(s["bar"]) + 3, top - 28), f"{s['label']}", fill=(220, 220, 220))
        d.text((x(s["bar"]) + 3, top - 14), f"bar {s['bar']}", fill=(150, 150, 150))
    for b in range(0, n, 8):
        d.line([x(b), top + plot, x(b), top + plot + 6], fill=(120, 120, 120))
        d.text((x(b) - 6, top + plot + 8), str(b), fill=(120, 120, 120))
    for key, colour in (("high", (90, 90, 200)), ("busy", (90, 170, 90)), ("bass", (240, 120, 60)), ("energy", (255, 255, 255))):
        v = a["per_bar"][key]
        pts = [(x(i) + step / 2, top + plot - min(1.2, v[i]) / 1.2 * plot) for i in range(n)]
        d.line(pts, fill=colour, width=3 if key == "energy" else 1)
    for drop in a["drops"]:
        d.line([x(drop["bar"]), top - 4, x(drop["bar"]), top + plot], fill=(255, 220, 0), width=3 if drop.get("biggest") else 2)
        d.text((x(drop["bar"]) + 3, top + 4), f"DROP {drop['t']:.2f}s" + (" *" if drop.get("biggest") else ""), fill=(255, 220, 0))
        d.rectangle([x(drop["bar"] - drop["riser"]), top + plot - 8, x(drop["bar"]), top + plot], fill=(255, 220, 0))
    bar = 240 / a["bpm"]
    for v in a["vocals"]:
        bx = left + (v["t"] - a["bar0"]) / bar * step
        d.rectangle([bx, top + plot + 30, bx + max(2, v["beats"] / 4 * step), top + plot + 44],
                    fill=(120, 230, 255) if v["clear"] else (60, 90, 110))
    d.text((left, top + plot + 50), "vocal phrases (bright: outside the drops)   white: energy   orange: bass   green: drums   blue: highs   "
                                    "yellow: drops and their risers", fill=(170, 170, 170))
    d.text((left, 6), f"{a['slug']}   {a['bpm']:.3f} BPM   BAR0 {a['bar0']:.3f} s   {a['duration']:.1f} s", fill=(255, 255, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out


def run(song: Path, bpm: float | None = None, shift: int = 0, force: bool = True, log=print) -> dict:
    """Analyse `song`, save the JSON and the picture, and return the analysis (the cache if force is False)."""
    cached = None if force else load(song.stem)
    if cached:
        return cached
    a = analyze(song, bpm, shift, log)
    ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)
    analysis_path(song.stem).write_text(json.dumps(a))
    picture(a, ANALYSIS_DIR / f"{song.stem}.png")
    return a


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("song", type=Path)
    p.add_argument("--bpm", type=float, help="the rough tempo, if the guess is off by a lot (searched +-4 BPM)")
    p.add_argument("--shift", type=int, default=0, help="move bar one by this many beats (if the downbeat is wrong)")
    a = p.parse_args()
    result = run(a.song, a.bpm, a.shift)
    print(report(result))
    print(f"\nSaved {analysis_path(a.song.stem).relative_to(ROOT)} and {a.song.stem}.png beside it")


if __name__ == "__main__":
    main()
