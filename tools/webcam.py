"""Webcam capture so Claude can see the laser output.

Run from the Terminal panel (macOS gives camera access to the terminal app, not to Claude's own shell):
  .venv/bin/python -m tools.webcam --snap            # one still -> captures/snap-<epoch>.jpg
  .venv/bin/python -m tools.webcam --record 120      # video  -> captures/cam-<epoch>.mp4

The epoch in the file name is the wall-clock start, so frames can be matched to a show log's times.
Frames are pulled out afterwards with tools.webcam --frames FILE --at SECONDS... (no camera needed).
"""

from __future__ import annotations

import argparse
import subprocess
import time
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "captures"
DEVICE = "0"   # FaceTime HD Camera (ffmpeg -f avfoundation -list_devices true -i "")


def _cam_args(device: str) -> list[str]:
    return ["ffmpeg", "-hide_banner", "-loglevel", "error", "-f", "avfoundation", "-framerate", "30",
            "-video_size", "1280x720", "-pixel_format", "nv12", "-i", f"{device}:none"]


def snap(device: str) -> Path:
    path = OUT / f"snap-{int(time.time())}.jpg"
    # skip the first second: the camera's auto-exposure needs a moment
    subprocess.run(_cam_args(device) + ["-ss", "1.0", "-frames:v", "1", "-y", str(path)], check=True)
    return path


def record(seconds: float, device: str, fps: int) -> Path:
    start = time.time()
    path = OUT / f"cam-{start:.2f}.mp4"
    subprocess.run(_cam_args(device) + ["-t", str(seconds), "-r", str(fps), "-c:v", "libx264", "-preset",
                                        "ultrafast", "-pix_fmt", "yuv420p", "-y", str(path)], check=True)
    return path


def frames(video: Path, at: list[float], width: int = 640) -> list[Path]:
    """Stills at the given offsets (seconds from the start of the video)."""
    out = []
    for t in at:
        path = video.with_name(f"{video.stem}-{t:07.2f}.jpg")
        subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(video),
                        "-frames:v", "1", "-vf", f"scale={width}:-1", "-y", str(path)], check=True)
        out.append(path)
    return out


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--snap", action="store_true")
    p.add_argument("--record", type=float, metavar="SECONDS")
    p.add_argument("--fps", type=int, default=10)
    p.add_argument("--device", default=DEVICE)
    p.add_argument("--frames", type=Path, metavar="VIDEO")
    p.add_argument("--at", type=float, nargs="*", default=[])
    args = p.parse_args()
    OUT.mkdir(exist_ok=True)
    if args.snap:
        print(snap(args.device))
    if args.record:
        print(f"Recording {args.record:.0f} s from {time.strftime('%H:%M:%S')}...")
        print(record(args.record, args.device, args.fps))
    if args.frames:
        for f in frames(args.frames, args.at):
            print(f)


if __name__ == "__main__":
    main()
