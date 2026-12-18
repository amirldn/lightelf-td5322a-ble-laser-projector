"""Render a show to an MP4 that approximates what the laser draws, for reviewing away from the projector.

    .venv/bin/python -m tools.render_video                       # the NYE countdown -> renders/countdown.mp4
    .venv/bin/python -m tools.render_video --from -30 --until 30 --out renders/midnight.mp4

What is simulated (it is a preview, not a capture):
* drawn frames: the exact points sent to the laser, as glowing lines, with the firmware motion approximated
  (v-spin / h-spin = coin turns, rotate, zoom pulse, scroll, warp, draw-on);
* Program scenes: the projector's own point data (geometric groups) or a webcam still (animated groups), with
  size, fixed angle / spin, flips, colour and keyframe stepping (a list starts at its 2nd scene, then loops);
* Line-family built-ins: the app's own animated previews (picker/fx).
A caption bar shows the wall-clock time, the time to midnight and the current cue, so notes can point at a moment.
Output goes to renders/ (gitignored).
"""

from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from lightelf import show

ROOT = Path(__file__).resolve().parent.parent
FX_THUMBS = ROOT / "picker" / "fx"
PROGRAM_THUMBS = ROOT / "picker" / "program"

W, H, SQUARE, BAR = 960, 600, 540, 60          # canvas, laser area, caption bar
RGB = {1: (255, 50, 40), 2: (50, 255, 90), 3: (70, 110, 255), 4: (255, 230, 50), 5: (50, 235, 255),
       6: (215, 70, 255), 7: (255, 255, 255)}
CYCLE = [1, 4, 2, 5, 3, 6]


def _attach_scenes():
    """Keep each Program cue's scene list on the cue (show.program only keeps the encoded command)."""
    original = show.program

    def program(at, label, scene, **live):
        cue = original(at, label, scene, **live)
        cue.scenes = scene if isinstance(scene, list) else [scene]
        return cue

    show.program = program


def speed(v: int) -> float:
    """Firmware motion value 128..255 -> radians per second (roughly what the webcam showed)."""
    return 0.6 + 7.0 * max(0, v - 128) / 127


# --- drawn frames ---------------------------------------------------------------------------------

def frame_lines(points, cnf, t):
    """[(x1, y1, x2, y2, colour)] in laser units after the firmware motion at t seconds into the look."""
    c = cnf or [0] * 13
    size, zoom, rot, hspin, vspin, sx, sy, warp, draw = (c[4], c[5], c[6], c[7], c[8], c[9], c[10], c[11], c[12])
    scale = 1.0 - 0.6 * size / 255
    if zoom >= 128:
        scale *= 0.62 + 0.38 * (0.5 + 0.5 * math.sin(speed(zoom) * t))
    ang = speed(rot) * t if rot >= 128 else 0.0
    cx = math.cos(speed(vspin) * t) if vspin >= 128 else 1.0
    cy = math.cos(speed(hspin) * t) if hspin >= 128 else 1.0
    amp = 40 * warp / 255
    visible = len(points)
    if draw >= 128:
        visible = int(len(points) * ((speed(draw) * t / (2 * math.pi)) % 1.0)) + 1

    def tf(x, y):
        if amp:
            x += amp * math.sin(y / 55 + 3 * t * warp / 255)
        if sx >= 128:
            x = ((x + 140 * speed(sx) * t + 400) % 800) - 400
        if sy >= 128:
            y = ((y + 140 * speed(sy) * t + 400) % 800) - 400
        x, y = x * scale * cx, y * scale * cy
        if ang:
            x, y = x * math.cos(ang) - y * math.sin(ang), x * math.sin(ang) + y * math.cos(ang)
        return x, y

    out, prev = [], None
    for i, p in enumerate(points[:visible]):
        x, y = tf(p[0], p[1])
        if prev is not None and p[2]:
            out.append((prev[0], prev[1], x, y, p[2]))
        prev = (x, y)
    return out


# --- Program scenes ---------------------------------------------------------------------------------

def scene_at(scenes, t):
    """The scene showing t seconds into a list that starts at its 2nd scene and loops."""
    if len(scenes) == 1:
        return scenes[0], t
    order = scenes[1:] + scenes[:1]
    period = sum(s.seconds for s in order)
    t_in = t % period
    for s in order:
        if t_in < s.seconds:
            return s, t_in
        t_in -= s.seconds
    return order[-1], 0.0


def program_colour(value: int, own: int, i: int, t: float) -> int:
    if 80 <= value < 96 or own == 0:
        return own
    if value >= 192:
        return CYCLE[(i // 6 + int(t * 6)) % 6]
    table = {0: 7, 1: 1, 2: 6, 3: 3, 4: 2, 7: 4, 8: 4, 9: 5, 10: 5, 11: 6}
    return table.get(value // 16, 7)


_CATALOGUE = None


def program_lines(scene, t, t_cue):
    global _CATALOGUE
    from lightelf.program import catalogue
    if _CATALOGUE is None:
        try:
            _CATALOGUE = catalogue()
        except FileNotFoundError:
            _CATALOGUE = {}
    data = _CATALOGUE.get(scene.group, {}).get("graphics")
    if not data:
        return None
    pts = data[scene.picture]
    ch = scene.channels
    size, rot = ch.get("size", 0), ch.get("rotate", 64 if "rotate" not in ch else ch["rotate"])
    scale = 1.0 - 0.4 * min(size, 64) / 64 - (0.5 * (size - 64) / 156 if size > 64 else 0)
    if ch.get("zoom", 0) >= 128:
        scale *= 0.6 + 0.4 * (0.5 + 0.5 * math.sin(speed(ch["zoom"]) * t_cue))
    if "rotate" not in ch:
        ang = 0.0
    elif rot >= 128:
        ang = speed(rot) * t_cue
    else:
        ang = math.pi * (64 - min(rot, 64)) / 64
    def flip(v):
        if v >= 128:
            return math.cos(speed(v) * t_cue)
        return math.cos(math.pi / 2 * min(v, 32) / 32) if v else 1.0
    fx, fy = flip(ch.get("hflip", 0)), flip(ch.get("vflip", 0))
    ox = 120 * math.sin(speed(ch["hmove"]) * t_cue) if ch.get("hmove", 0) >= 128 else 0
    oy = 120 * math.cos(speed(ch["vmove"]) * t_cue) if ch.get("vmove", 0) >= 128 else 0
    visible = len(pts)
    if ch.get("draw", 0) >= 128:
        visible = int(len(pts) * ((speed(ch["draw"]) * t_cue / (2 * math.pi)) % 1.0)) + 1
    out, prev = [], None
    for i, p in enumerate(pts[:visible]):
        x, y = p[0] * 0.8 * scale * fx, p[1] * 0.8 * scale * fy
        x, y = x * math.cos(ang) - y * math.sin(ang) + ox, x * math.sin(ang) + y * math.cos(ang) + oy
        colour = program_colour(ch.get("color", 80), p[2], i, t_cue) if p[2] else 0
        if ch.get("flow", 0) >= 128 and colour:
            colour = CYCLE[(i // 8 + int(t_cue * speed(ch["flow"]))) % 6]
        if prev is not None and colour:
            out.append((prev[0], prev[1], x, y, colour))
        prev = (x, y)
    return out


# --- built-ins and stills -------------------------------------------------------------------------

_WEBP: dict = {}


def builtin_image(family, index, t):
    key = (family, index)
    if key not in _WEBP:
        path = FX_THUMBS / f"{family}_{index:03d}.webp"
        frames = []
        if path.exists():
            im = Image.open(path)
            for n in range(getattr(im, "n_frames", 1)):
                im.seek(n)
                frames.append((im.convert("RGB").resize((SQUARE, SQUARE)).point(lambda v: max(0, int((v - 30) * 1.2))),
                               (im.info.get("duration") or 80) / 1000))
        _WEBP[key] = frames
    frames = _WEBP[key]
    if not frames:
        return None
    total = sum(d for _, d in frames)
    t_in = t % total
    for img, d in frames:
        if t_in < d:
            return img
        t_in -= d
    return frames[-1][0]


_STILLS: dict = {}


def still_image(group, picture):
    key = (group, picture)
    if key not in _STILLS:
        path = PROGRAM_THUMBS / f"{group}_{picture:03d}.jpg"
        img = None
        if path.exists():
            src = Image.open(path).convert("RGB")
            side = min(src.size)
            left = (src.width - side) // 2
            img = src.crop((left, 0, left + side, side)).resize((SQUARE, SQUARE))
            # webcam stills of a lit wall: crush the wall to black so only the beams remain
            img = img.point(lambda v: max(0, int((v - 70) * 1.6)))
        _STILLS[key] = img
    return _STILLS[key]


# --- compositing -------------------------------------------------------------------------------------

def draw_lines(lines, unit=SQUARE / 800):
    layer = Image.new("RGB", (SQUARE, SQUARE))
    d = ImageDraw.Draw(layer)
    for x1, y1, x2, y2, c in lines:
        d.line([(SQUARE / 2 + x1 * unit, SQUARE / 2 - y1 * unit), (SQUARE / 2 + x2 * unit, SQUARE / 2 - y2 * unit)],
               fill=RGB.get(c, (255, 255, 255)), width=3)
    glow = layer.filter(ImageFilter.GaussianBlur(5))
    return Image.blend(glow, layer, 0.5).point(lambda v: min(255, int(v * 1.7)))


def laser_square(cue, t_cue):
    if cue is None or cue.kind == show.BLACKOUT:
        return None
    if cue.kind == show.FRAME:
        return draw_lines(frame_lines(cue.points, cue.cnf, t_cue))
    scenes = getattr(cue, "scenes", None)
    if scenes:
        scene, _ = scene_at(scenes, t_cue)
        lines = program_lines(scene, t_cue, t_cue)
        if lines is not None:
            return draw_lines(lines)
        return still_image(scene.group, scene.picture)
    if cue.effect:
        return builtin_image(*cue.effect, t_cue)
    return None


def clock(seconds_from_midnight: float) -> str:
    s = int(math.floor(seconds_from_midnight)) % 86400
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def render(cues, t0, t1, out: Path, fps: int = 20, header=None):
    cues = sorted(cues, key=lambda c: c.at)
    font = ImageFont.load_default(size=18)
    small = ImageFont.load_default(size=14)
    out.parent.mkdir(parents=True, exist_ok=True)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                           "-crf", "26", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out)],
                          stdin=subprocess.PIPE)
    n_frames = int((t1 - t0) * fps)
    idx, cache_key, cache_img = -1, None, None
    for f in range(n_frames):
        t = t0 + f / fps
        while idx + 1 < len(cues) and cues[idx + 1].at <= t:
            idx += 1
        cue = cues[idx] if idx >= 0 else None
        t_cue = t - cue.at if cue else 0.0
        still = cue is None or cue.kind == show.BLACKOUT or (
            cue.kind == show.FRAME and not any(v >= 128 for v in (cue.cnf or [])) and not (cue.cnf or [0] * 13)[11])
        sign = "-" if t < 0 else "+"
        rel = abs(t)
        head = header(t) if header else f"{clock(t)}   T{sign}{int(rel // 60)}:{int(rel % 60):02d}"
        key = (idx, None if still else round(t_cue * fps), head)
        if key != cache_key:
            canvas = Image.new("RGB", (W, H), (4, 4, 8))
            sq = laser_square(cue, t_cue)
            if sq is not None:
                canvas.paste(sq, ((W - SQUARE) // 2, 0))
            d = ImageDraw.Draw(canvas)
            d.rectangle([0, SQUARE, W, H], fill=(16, 16, 22))
            d.text((14, SQUARE + 8), head, fill=(255, 220, 90), font=font)
            label = cue.label if cue else ""
            d.text((14, SQUARE + 34), f"#{idx + 1}  {label}"[:110], fill=(220, 220, 230), font=small)
            d.text((W - 14, SQUARE + 8), "simulated preview", fill=(110, 110, 120), font=small, anchor="ra")
            cache_key, cache_img = key, canvas.tobytes()
        ff.stdin.write(cache_img)
        if f % (fps * 60) == 0:
            print(f"  {clock(t)}  ({f}/{n_frames} frames)", flush=True)
    ff.stdin.close()
    ff.wait()
    return out


def signage_reel(gap: float = 2.0):
    """Every signage scene once, back to back with a short dark gap, as cues from t = 0."""
    from shows import signage
    cues, t = [], 0.0
    for name, (build, _energy, _family) in signage.SCENES.items():
        cues.append(show.blackout(t, f"[{name}] next"))
        t += gap
        for n, step in enumerate(build(signage.Ctx(t=-3 * 3600.0)), 1):
            label = f"[{name}] {step.label}"
            if step.scenes is not None:
                cue = show.program(t, label, step.scenes)
            elif step.points is None:
                cue = show.blackout(t, f"[{name}] dark beat")
            else:
                cue = show.frame(t, label, step.points, step.motion)
            cues.append(cue)
            t += step.hold
    return cues, t


def render_song(fps: int = 20):
    """The Delilah show from the song's first sample to its end, then the song muxed in as the soundtrack."""
    from shows import delilah
    cues = delilah.cues()
    silent = ROOT / "renders" / "delilah-silent.mp4"
    out = ROOT / "renders" / "delilah.mp4"

    def head(t):
        b = (t - delilah.BAR0) / delilah.BAR
        name = next((s for first, s in reversed(delilah.SECTIONS) if b >= first), "intro")
        bar_beat = f"bar {int(b // 1)}  beat {int(b % 1 * 4) + 1}" if b >= 0 else "count-in"
        return f"Delilah   {int(t // 60)}:{int(t % 60):02d}   {bar_beat}   {name}"

    print(f"Rendering Delilah: {len(cues)} cues, {delilah.DURATION:.0f} s -> {silent}")
    render(cues, 0, delilah.DURATION, silent, fps, header=head)
    song = ROOT / delilah.AUDIO
    if not song.is_file():
        print(f"No {song}: kept the silent video only.")
        return silent
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-i", str(song), "-map", "0:v", "-map",
                    "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    str(out)], check=True)
    print(f"Saved {out} (with the song)")
    return out


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--from", dest="start", type=float, help="start, seconds from midnight (default: first cue - 2)")
    p.add_argument("--until", type=float, help="end, seconds from midnight (default: last cue + 20)")
    p.add_argument("--fps", type=int, default=20)
    p.add_argument("--out", type=Path, default=ROOT / "renders" / "countdown.mp4")
    p.add_argument("--signage", action="store_true", help="render every wayfinding sign once instead")
    p.add_argument("--delilah", action="store_true", help="render the Delilah music show, with the song if "
                                                         "music/delilah.mp3 is there")
    a = p.parse_args(argv)
    _attach_scenes()
    if a.signage:
        cues, end = signage_reel()
        out = a.out if a.out != ROOT / "renders" / "countdown.mp4" else ROOT / "renders" / "signage.mp4"
        print(f"Rendering the signage reel: {len(cues)} cues, {end:.0f} s -> {out}")
        render(cues, 0, end + 1, out, a.fps, header=lambda t: f"Signage reel   {int(t // 60)}:{int(t % 60):02d}")
        print(f"Saved {out}")
        return
    if a.delilah:
        return render_song(a.fps)
    from shows import nye_countdown
    cues = nye_countdown.cues()
    t0 = a.start if a.start is not None else min(c.at for c in cues) - 2
    t1 = a.until if a.until is not None else max(c.at for c in cues) + 20
    print(f"Rendering {len(cues)} cues, {t1 - t0:.0f} s at {a.fps} fps -> {a.out}")
    render(cues, t0, t1, a.out, a.fps)
    print(f"Saved {a.out}")


if __name__ == "__main__":
    sys.exit(main())
