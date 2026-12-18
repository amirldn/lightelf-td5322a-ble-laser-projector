"""Measure how a video's visuals move and how they sit on its music.

Use it on a reference (a laser show clip you want to learn from) and on our own renders, so both are judged by
the same numbers:

  .venv/bin/python -m tools.video_sync reference.mp4
  .venv/bin/python -m tools.video_sync renders/delilah.mp4 --marks 0:intro,35.6:drop1,64.2:break

It reports, from the picture:
  * motion per second: mean absolute change between consecutive frames (0-255 grey levels), over the whole
    frame and per lit pixel. Use the per-lit-pixel figure to compare a render (mostly black margin) with a
    phone clip of a real show (beams fill the frame).
  * change events per second: peaks in that motion, i.e. how often something visibly happens.
  * strobe runs: bursts of big changes at a steady spacing (flicker chases), with their spacing.
  * blackouts: spans where the picture is dark, with their length.
and, from the soundtrack (if the video has one, or from --audio):
  * the tempo and where the change events fall within the beat (a phase histogram in eighths of a beat),
    and each blackout's distance to the next beat.
With --marks it also summarises motion per section. --sheet writes contact sheets (6 frames a second,
labelled with their time) so you can look at what the numbers describe.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import tempfile

import numpy as np

W, H = 72, 128   # analysis size; small is enough for motion and fast to decode


def frames(path: str, fps: float | None = None):
    """Grey frames (n, H, W) at the video's own rate (or fps), and that rate."""
    probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                            "stream=r_frame_rate", "-of", "csv=p=0", path], capture_output=True, text=True)
    num, den = (probe.stdout.strip() or "30/1").split("/")
    rate = fps or float(num) / float(den or 1)
    vf = f"fps={rate},scale={W}:{H},format=gray"
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-an", "-vf", vf, "-f", "rawvideo", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32), rate


def audio(path: str, sr: int = 22050):
    """Mono samples from a video or audio file, or None if it has no audio."""
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "a.wav")
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), wav],
                           capture_output=True)
        if r.returncode or not os.path.exists(wav):
            return None
        import librosa
        y, _ = librosa.load(wav, sr=sr)
        return y if len(y) > sr else None


def peaks(x, floor):
    return [i for i in range(1, len(x) - 1) if x[i] > floor and x[i] >= x[i - 1] and x[i] >= x[i + 1]]


def strobe_runs(times, min_len=5, tol=0.35):
    """Runs of at least min_len events whose spacing stays within tol of the run's median spacing."""
    runs, i = [], 0
    while i < len(times) - 1:
        j = i + 1
        while j < len(times) and times[j] - times[j - 1] < 0.4:
            j += 1
        seg = times[i:j]
        if len(seg) >= min_len:
            gaps = np.diff(seg)
            med = float(np.median(gaps))
            if np.all(np.abs(gaps - med) <= tol * med + 0.04):
                runs.append((float(seg[0]), float(seg[-1]), med, len(seg)))
            else:   # accelerating or irregular: report it as such
                runs.append((float(seg[0]), float(seg[-1]), -float(np.mean(gaps)), len(seg)))
        i = j
    return runs


def analyse(path: str, audio_path: str | None = None, marks=None, bpm: float | None = None) -> dict:
    v, rate = frames(path)
    d = np.abs(np.diff(v, axis=0))
    diff = d.mean((1, 2))
    lum = v.mean((1, 2))
    # Change per lit pixel: fair between a full-frame phone clip and a render that is mostly black margin.
    lit = (v[1:] > 24) | (v[:-1] > 24)
    lit_n = lit.sum((1, 2))
    lit_motion = np.where(lit_n > 20, (d * lit).sum((1, 2)) / np.maximum(lit_n, 1), 0.0)
    t = (np.arange(len(diff)) + 1) / rate
    dur = len(v) / rate
    # Events and strobe hits are counted on the per-lit-pixel motion, so a render that is mostly black margin
    # registers the same visible changes as a full-frame phone clip.
    ev = t[peaks(lit_motion, max(10.0, float(np.percentile(lit_motion, 70))))]
    big = t[peaks(lit_motion, max(30.0, float(np.percentile(lit_motion, 92))))]

    dark = lum < max(6.0, float(np.percentile(lum, 5)) + 2)
    blackouts, s = [], None
    for i, d in enumerate(np.append(dark, False)):
        if d and s is None:
            s = i
        elif not d and s is not None:
            if (i - s) / rate >= 0.25:
                blackouts.append((round(s / rate, 2), round(i / rate, 2)))
            s = None

    out = {
        "file": os.path.basename(path), "seconds": round(dur, 2), "fps": round(rate, 2),
        "motion_per_second": [round(float(diff[int(k * rate):int((k + 1) * rate)].mean()), 1)
                              for k in range(int(dur)) if int(k * rate) < len(diff)],
        "mean_motion": round(float(diff.mean()), 1),
        "lit_motion": round(float(lit_motion.mean()), 1),
        "lit_motion_per_second": [round(float(lit_motion[int(k * rate):int((k + 1) * rate)].mean()), 1)
                                  for k in range(int(dur)) if int(k * rate) < len(diff)],
        "events_per_second": round(len(ev) / max(dur, 1e-6), 2),
        "strobe_runs": [{"from": round(a, 2), "to": round(b, 2), "count": n,
                         "spacing": round(g, 3) if g > 0 else None,
                         "accelerating_mean_gap": round(-g, 3) if g < 0 else None}
                        for a, b, g, n in strobe_runs(big)],
        "blackouts": [{"from": a, "to": b, "length": round(b - a, 2)} for a, b in blackouts],
    }

    y = audio(audio_path or path)
    if y is not None:
        import librosa
        tempo, beats = librosa.beat.beat_track(y=y, sr=22050, units="time", start_bpm=bpm or 120)
        beats = np.asarray(beats)
        if len(beats) > 4:
            period = float(np.median(np.diff(beats)))
            ph = []
            for e in ev:
                j = np.searchsorted(beats, e) - 1
                if 0 <= j < len(beats) - 1:
                    ph.append((e - beats[j]) / (beats[j + 1] - beats[j]))
            out["tempo_bpm"] = round(60 / period, 1)
            out["beat_seconds"] = round(period, 3)
            out["event_phase_in_eighths"] = np.histogram(ph, bins=8, range=(0, 1))[0].tolist()
            for b in out["blackouts"]:
                nxt = beats[beats >= b["to"] - 0.15]
                b["next_beat_after_end"] = round(float(nxt[0] - b["to"]), 2) if len(nxt) else None

    if marks:
        edges = sorted(marks) + [(dur, "end")]
        sec = []
        for (a, name), (b, _) in zip(edges, edges[1:]):
            m = (t >= a) & (t < b)
            if m.any():
                sec.append({"section": name, "from": round(a, 1), "to": round(b, 1),
                            "motion": round(float(diff[m].mean()), 1),
                            "lit_motion": round(float(lit_motion[m].mean()), 1),
                            "events_per_second": round(float(((ev >= a) & (ev < b)).sum() / max(b - a, 1e-6)), 2)})
        out["sections"] = sec
    return out


def contact_sheets(path: str, outdir: str, per_second: int = 6, cols: int = 24, rows: int = 4):
    from PIL import Image, ImageDraw
    os.makedirs(outdir, exist_ok=True)
    with tempfile.TemporaryDirectory() as d:
        subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", f"fps={per_second},scale=96:-2",
                        os.path.join(d, "f%05d.png")], check=True)
        files = sorted(os.listdir(d))
        names = []
        for s in range(0, len(files), cols * rows):
            chunk = files[s:s + cols * rows]
            w, h = Image.open(os.path.join(d, chunk[0])).size
            sheet = Image.new("RGB", (cols * w, rows * h))
            for i, f in enumerate(chunk):
                im = Image.open(os.path.join(d, f)).convert("RGB")
                ImageDraw.Draw(im).text((2, 2), f"{(s + i) / per_second:.1f}", fill=(255, 255, 0))
                sheet.paste(im, ((i % cols) * w, (i // cols) * h))
            name = os.path.join(outdir, f"sheet{s // (cols * rows):02d}.png")
            sheet.save(name)
            names.append(name)
    return names


def parse_marks(text: str):
    out = []
    for part in text.split(","):
        at, _, name = part.partition(":")
        out.append((float(at), name or at))
    return out


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("video")
    p.add_argument("--audio", help="soundtrack to use instead of the video's own")
    p.add_argument("--bpm", type=float, help="rough tempo hint for the beat tracker")
    p.add_argument("--marks", help="sections as seconds:name,seconds:name,...")
    p.add_argument("--sheet", metavar="DIR", help="also write labelled contact sheets to DIR")
    p.add_argument("--json", action="store_true", help="print the full result as JSON")
    a = p.parse_args(argv)

    r = analyse(a.video, a.audio, parse_marks(a.marks) if a.marks else None, a.bpm)
    if a.json:
        print(json.dumps(r, indent=1))
    else:
        print(f"{r['file']}: {r['seconds']} s at {r['fps']} fps")
        print(f"mean motion {r['mean_motion']} over the whole frame; {r['lit_motion']} per lit pixel "
              f"(compare renders by the per-lit-pixel figure)")
        print(f"change events {r['events_per_second']} per second")
        if "tempo_bpm" in r:
            print(f"tempo {r['tempo_bpm']} BPM (beat {r['beat_seconds']} s); "
                  f"events by eighth of the beat: {r['event_phase_in_eighths']}")
        print("motion per second:", " ".join(f"{m:.0f}" for m in r["motion_per_second"]))
        for s in r["strobe_runs"]:
            kind = f"every {s['spacing']} s" if s["spacing"] else f"accelerating, mean gap {s['accelerating_mean_gap']} s"
            print(f"strobe run {s['from']}-{s['to']} s: {s['count']} hits, {kind}")
        for b in r["blackouts"]:
            extra = f", next beat {b['next_beat_after_end']} s after" if b.get("next_beat_after_end") is not None else ""
            print(f"blackout {b['from']}-{b['to']} s ({b['length']} s{extra})")
        for s in r.get("sections", []):
            print(f"  {s['section']:<16} {s['from']:>6}-{s['to']:<6} motion {s['motion']:>5}  "
                  f"lit {s['lit_motion']:>5}  events/s {s['events_per_second']}")
    if a.sheet:
        for n in contact_sheets(a.video, a.sheet):
            print("sheet", n)


if __name__ == "__main__":
    main()
