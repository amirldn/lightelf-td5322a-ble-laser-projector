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


ZOOM_LOOP = 0.9   # seconds per loop of a drawn frame's size animation (cnf 5 below 128); a guess until filmed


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
    elif zoom:   # FINDINGS section 4: ~30 grows from a point on a loop, ~70 shrinks on a loop, ~110 pulses
        loop = (t / ZOOM_LOOP) % 1.0
        scale *= max(0.03, loop) if zoom < 50 else max(0.03, 1 - loop) if zoom < 90 else \
            0.62 + 0.38 * (0.5 + 0.5 * math.cos(2 * math.pi * loop))
    ang = speed(rot) * t if rot >= 128 else math.pi / 2 * rot / 32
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
    wave = ch.get("wave", 0)
    amp = 8 + 34 * (wave - 128) / 127 if wave >= 128 else 0
    out, prev = [], None
    for i, p in enumerate(pts[:visible]):
        x, y = p[0] * 0.8 * scale * fx, p[1] * 0.8 * scale * fy
        if amp:   # wobbly lines: a travelling ripple across the picture
            x, y = (x + amp * math.sin(y / 60 + speed(wave) * 1.6 * t_cue),
                    y + amp * math.sin(x / 60 + speed(wave) * 1.6 * t_cue))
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


# --- haze: the beams in the air, not just the picture on the wall ----------------------------------------

WALL_SCALE, APERTURE = 0.6, (W // 2, SQUARE - 18)   # the wall picture shrinks into the room; the projector sits low
_HAZE = None


def _haze_layers():
    """Two smooth noise fields, wider than the frame, that drift past each other: slow-moving haze."""
    global _HAZE
    if _HAZE is None:
        import numpy as np
        rng = np.random.default_rng(7)
        layers = []
        for cells in ((24, 10), (40, 16)):
            small = Image.fromarray((rng.random(cells[::-1]) * 255).astype("uint8"), "L")
            big = small.resize((W * 2, SQUARE), Image.BICUBIC).filter(ImageFilter.GaussianBlur(18))
            layers.append(np.asarray(big, dtype=np.float32) / 255)
        _HAZE = layers
    return _HAZE


def haze_view(sq, t: float, rays: int = 1400, steps: int = 150):
    """The room as you'd see it with a haze machine on: every lit point of the picture is a beam from the
    projector's aperture to the wall, glowing where the haze is thick. A beam's share of the light is the
    picture's total divided by how much is drawn, so one beam is blinding and a big drawing is fainter."""
    import numpy as np
    canvas = np.zeros((SQUARE, W, 3), dtype=np.float32)
    side = int(SQUARE * WALL_SCALE)
    left, top = (W - side) // 2, 14
    a1, a2 = _haze_layers()
    shift1, shift2 = int(t * 9) % W, int(t * 15) % W
    density = 0.2 + 0.75 * a1[:, shift1:shift1 + W] ** 1.5 + 0.55 * a2[:, W - shift2:2 * W - shift2] ** 2
    if sq is not None:
        wall = np.asarray(sq.resize((side, side), Image.BILINEAR), dtype=np.float32) / 255
        lum = wall.max(axis=2)
        ys, xs = np.nonzero(lum > 0.3)
        if len(xs):
            if len(xs) > rays:
                pick = np.random.default_rng(int(t * 20) % 2 ** 32).choice(len(xs), rays, replace=False)
                ys, xs = ys[pick], xs[pick]
            colour = wall[ys, xs]                                            # (N, 3)
            s = np.linspace(0.02, 1.0, steps, dtype=np.float32)[None, :]
            ax, ay = APERTURE
            px = (ax + s * (left + xs[:, None] - ax)).astype(int)
            py = (ay + s * (top + ys[:, None] - ay)).astype(int)
            ok = (px >= 0) & (px < W) & (py >= 0) & (py < SQUARE)
            idx = (py * W + px)[ok]
            weight = 9.0 / max(len(xs), 25) ** 0.75
            for ch in range(3):
                w = np.broadcast_to(colour[:, ch:ch + 1] * weight, px.shape)[ok]
                canvas[:, :, ch] += np.bincount(idx, weights=w, minlength=SQUARE * W).reshape(SQUARE, W)
            for ch in range(3):                                                   # soften rays into sheets
                layer = Image.fromarray(np.clip(canvas[:, :, ch] * 60, 0, 255).astype("uint8"), "L")
                canvas[:, :, ch] = np.asarray(layer.filter(ImageFilter.GaussianBlur(1.6)), dtype=np.float32) / 60
            canvas *= density[:, :, None]
            canvas[top:top + side, left:left + side] += wall * 0.9                # the picture on the wall
    beams = 1 - np.exp(-canvas * 2.2)
    img = Image.fromarray((np.clip(beams, 0, 1) * 255).astype("uint8"), "RGB")
    glow = img.filter(ImageFilter.GaussianBlur(3))
    room = img.filter(ImageFilter.GaussianBlur(40)).point(lambda v: v // 3)  # light scattering round the room
    out = Image.blend(Image.blend(img, glow, 0.5), room, 0.15).point(lambda v: min(255, int(v * 1.5)))
    ambient = Image.fromarray((density * 9).astype("uint8"), "L").convert("RGB")   # the haze itself, barely lit
    return Image.fromarray(np.minimum(255, np.asarray(out, dtype=np.int16) + np.asarray(ambient)).astype("uint8"))


def clock(seconds_from_midnight: float) -> str:
    s = int(math.floor(seconds_from_midnight)) % 86400
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def render(cues, t0, t1, out: Path, fps: int = 20, header=None, haze: bool = False, trace_in: bool = False):
    """trace_in: show a drawn frame arriving (the projector draws the part it has while the rest is still on the
    wire, FINDINGS section 1), so a frame writes itself in over its send time and lands complete on its beat."""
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
            cue.kind == show.FRAME and not any(v >= 128 for v in (cue.cnf or [])) and not (cue.cnf or [0] * 13)[11]
            and not (cue.cnf or [0] * 13)[5])
        arriving = None
        if trace_in and idx + 1 < len(cues):
            nxt = cues[idx + 1]
            if nxt.kind in (show.FRAME, show.BLACKOUT) and nxt.send_start <= t:
                # A list upload or mode switch preceding the actual draw is invisible.
                duration = show.command_seconds(nxt.commands[-1])
                if t >= nxt.at - duration:
                    share = 1 - (nxt.at - t) / duration
                    arriving, still = nxt.points[:int(len(nxt.points) * share)], False
        sign = "-" if t < 0 else "+"
        rel = abs(t)
        head = header(t) if header else f"{clock(t)}   T{sign}{int(rel // 60)}:{int(rel % 60):02d}"
        key = (idx, None if still else round(t_cue * fps), head, f if haze else None)
        if key != cache_key:
            canvas = Image.new("RGB", (W, H), (4, 4, 8))
            sq = laser_square(cue, t_cue) if arriving is None else draw_lines(frame_lines(arriving, None, 0.0))
            if haze:
                canvas.paste(haze_view(sq, t), (0, 0))
            elif sq is not None:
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


def render_song(name: str = "delilah", fps: int = 20, haze: bool = False, lyrics: Path | None = None,
                start: float | None = None, until: float | None = None):
    """A music show (shows/songs.py) from the song's first sample to its end, then the song muxed in as the
    soundtrack. lyrics: a text file of lines for the show's vocal phrases instead of its own private lyrics file;
    the render is then saved as <name>-lyrics*.mp4. start/until: render only that part of the song (a clip)."""
    from shows import songs
    song = songs.load(name)
    cues = song.cues(lyrics.read_text() if lyrics else None)
    if lyrics:
        print(song.slot_report(lyrics.read_text()))
    t0, t1 = start or 0.0, min(until or song.DURATION, song.DURATION)
    tag = ("-lyrics" if lyrics else "") + ("-haze" if haze else "") + ("-clip" if (t0, t1) != (0.0, song.DURATION) else "")
    silent = ROOT / "renders" / f"{name}{tag}-silent.mp4"
    out = ROOT / "renders" / f"{name}{tag}.mp4"
    title = song.TITLE.split(" (")[0]

    def head(t):
        b = (t - song.BAR0) / song.BAR
        section = next((s for first, s in reversed(song.SECTIONS) if b >= first), "intro")
        bar_beat = f"bar {int(b // 1)}  beat {int(b % 1 * 4) + 1}" if b >= 0 else "count-in"
        return f"{title}   {int(t // 60)}:{int(t % 60):02d}   {bar_beat}   {section}"

    print(f"Rendering {title}: {len(cues)} cues, {song.DURATION:.0f} s -> {silent}")
    render(cues, t0, t1, silent, fps, header=head, haze=haze, trace_in=True)
    audio = songs.find_audio(song.AUDIO)
    if not audio.is_file():
        print(f"No {audio}: kept the silent video only.")
        return silent
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent), "-ss", f"{t0:.3f}", "-i", str(audio), "-map", "0:v", "-map",
                    "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    str(out)], check=True)
    print(f"Saved {out} (with the song)")
    return out


def write_cues(cues, path: Path, start: float = 0.0, reel: bool = True, bar=None):
    """The cue list for the review page: {start, reel, cues: [{n, at, label, kind, motion}]}, `at` in the
    render's own time base (seconds from midnight for the countdown, from the start for reels and songs).
    bar: for a song, a function seconds -> bar number, shown as "[bar N]" so notes can name the bar."""
    import json
    tag = (lambda c: f"[bar {bar(c.at)}] ") if bar else (lambda c: "")
    rows = [{"n": n, "at": round(c.at, 3), "label": tag(c) + c.label,
             "kind": "program" if show.is_program(c) else c.kind, "motion": c.motion}
            for n, c in enumerate(sorted(cues, key=lambda c: c.at), 1)]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"start": start, "reel": reel, "cues": rows}, indent=1))
    print(f"Saved the cue list to {path}")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--from", dest="start", type=float, help="start, seconds from midnight (default: first cue - 2)")
    p.add_argument("--until", type=float, help="end, seconds from midnight (default: last cue + 20)")
    p.add_argument("--fps", type=int, default=20)
    p.add_argument("--out", type=Path, default=ROOT / "renders" / "countdown.mp4")
    p.add_argument("--countdown-audio", action="store_true", help="include the private Eagle Rock MP3 at its NYE cue")
    p.add_argument("--signage", action="store_true", help="render every wayfinding sign once instead")
    p.add_argument("--haze", action="store_true", help="show the beams in the air, as in a hazy room")
    p.add_argument("--song", metavar="NAME", help="render a music show (delilah, run: see shows/songs.py), with the "
                                                  "song if its MP3 is in music/")
    p.add_argument("--delilah", action="store_const", const="delilah", dest="song", help="the same as --song delilah")
    p.add_argument("--lyrics", type=Path, help="with --song: a text file of lines for the vocal phrases")
    p.add_argument("--cues-json", type=Path, help="also write the cue list for the review page to this file")
    a = p.parse_args(argv)
    _attach_scenes()
    if a.signage:
        cues, end = signage_reel()
        if a.cues_json:
            write_cues(cues, a.cues_json)
        out = a.out if a.out != ROOT / "renders" / "countdown.mp4" else ROOT / "renders" / "signage.mp4"
        print(f"Rendering the signage reel: {len(cues)} cues, {end:.0f} s -> {out}")
        render(cues, 0, end + 1, out, a.fps, header=lambda t: f"Signage reel   {int(t // 60)}:{int(t % 60):02d}")
        print(f"Saved {out}")
        return
    if a.song:
        if a.cues_json:
            from shows import songs
            song = songs.load(a.song)
            write_cues(song.cues(a.lyrics.read_text() if a.lyrics else None), a.cues_json,
                       bar=lambda t: max(-1, math.floor((t - song.BAR0) / song.BAR + 1e-6)))
        render_song(a.song, a.fps, a.haze, a.lyrics, a.start, a.until)
        return
    from shows import nye_countdown
    cues = nye_countdown.cues()
    t0 = a.start if a.start is not None else min(c.at for c in cues) - 2
    t1 = a.until if a.until is not None else max(c.at for c in cues) + 20
    if a.cues_json:
        write_cues(cues, a.cues_json, start=t0, reel=False)
    print(f"Rendering {len(cues)} cues, {t1 - t0:.0f} s at {a.fps} fps -> {a.out}")
    if a.countdown_audio:
        from shows import eagle_rock
        if not eagle_rock.AUDIO.is_file():
            p.error(f"Missing {eagle_rock.AUDIO}")
        offset = t0 + eagle_rock.DROP
        if offset >= eagle_rock.DURATION or t1 <= -eagle_rock.DROP:
            p.error("Selected interval does not overlap the countdown music")
        silent = a.out.with_suffix(".silent.mp4")
        render(cues, t0, t1, silent, a.fps, haze=a.haze)
        delay = round(max(0, -offset) * 1000)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(silent),
                        "-ss", str(max(0, offset)), "-i", str(eagle_rock.AUDIO),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                        "-af", f"adelay={delay}:all=1,apad", "-shortest", "-movflags", "+faststart",
                        str(a.out)], check=True)
        silent.unlink()
    else:
        render(cues, t0, t1, a.out, a.fps, haze=a.haze)
    print(f"Saved {a.out}")


if __name__ == "__main__":
    sys.exit(main())
