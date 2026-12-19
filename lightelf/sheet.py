"""Contact sheets: one tile per cue (frame preview, built-in thumbnail, or blackout)."""

from __future__ import annotations

import re
from pathlib import Path

from . import art, show

ROOT = Path(__file__).resolve().parent.parent
FX_THUMBS = ROOT / "picker" / "fx"   # read-only: the picker's per-effect thumbnails
PROGRAM_THUMBS = ROOT / "picker" / "program"   # webcam stills of the animated Program graphics


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")[:40]


def contact_sheet(cues: list[show.Cue], sheet_path: Path, *, captions: list[str] | None = None,
                  frames_dir: Path | None = None, cols: int = 8, tile: int = 300) -> Path:
    """Render cues as a grid. With frames_dir, also save each custom frame as its own PNG there."""
    from PIL import Image, ImageDraw, ImageFont

    captions = captions or [f"{n}. {show.when(c.at)}  {c.label}" for n, c in enumerate(cues, 1)]
    caption_h = 46
    rows = max(1, -(-len(cues) // cols))
    sheet = Image.new("RGB", (cols * tile, rows * (tile + caption_h)), (0, 0, 0))
    font = ImageFont.load_default(size=13)
    small = ImageFont.load_default(size=11)
    for n, (cue, caption) in enumerate(zip(cues, captions), 1):
        img = tile_for(cue, tile)
        if cue.kind == show.FRAME and frames_dir is not None:
            img.save(frames_dir / f"{n:02d}_{slug(cue.label)}.png")
        x, y = (n - 1) % cols * tile, (n - 1) // cols * (tile + caption_h)
        sheet.paste(img, (x, y))
        d = ImageDraw.Draw(sheet)
        d.rectangle([x, y, x + tile - 1, y + tile - 1], outline=(50, 50, 60))
        d.text((x + 6, y + tile + 4), caption[:44], fill=(230, 230, 230), font=font)
        info = cue.motion if cue.kind != show.FRAME else f"{len(cue.points)} pts · {cue.motion}"
        d.text((x + 6, y + tile + 24), info[:52], fill=(150, 150, 160), font=small)
    sheet_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(sheet_path)
    return sheet_path


def tile_for(cue: show.Cue, tile: int, *, captions: bool = True):
    """One cue as a square picture: a drawn frame, a Program graphic, a built-in's thumbnail, or black.
    captions=False leaves out the corner label (the phone console says what it is in words)."""
    from PIL import Image, ImageDraw, ImageFont

    font = ImageFont.load_default(size=13)
    if cue.kind == show.FRAME and cue.points:
        return _frame_tile(cue.points, tile)
    if cue.kind == show.BUILTIN and cue.motion.startswith("program "):
        img = _program_tile(cue.motion, tile)
        if captions:
            ImageDraw.Draw(img).text((8, 8), "PROGRAM " + " ".join(cue.motion.split()[1:3]), fill=(255, 255, 255),
                                     font=font)
        return img
    if cue.kind == show.BUILTIN:
        family, index = cue.effect
        thumb = FX_THUMBS / f"{family}_{index:03d}.webp"
        img = Image.new("RGB", (tile, tile), (20, 20, 28))
        if thumb.exists():
            src = Image.open(thumb)
            src.seek(getattr(src, "n_frames", 1) // 2)
            img = src.convert("RGB").resize((tile, tile))
        if captions:
            ImageDraw.Draw(img).text((8, 8), f"BUILT-IN {family} {index}", fill=(255, 255, 255), font=font)
        return img
    img = Image.new("RGB", (tile, tile), (0, 0, 0))
    if captions:
        ImageDraw.Draw(img).text((tile // 2, tile // 2), "BLACKOUT", fill=(90, 90, 90), font=font, anchor="mm")
    return img


def _frame_tile(points, tile: int):
    from PIL import Image
    import tempfile

    with tempfile.NamedTemporaryFile(suffix=".png") as tmp:
        art.preview_png(points, tmp.name, size=tile)
        return Image.open(tmp.name).convert("RGB")


def _program_tile(motion: str, tile: int):
    """Webcam still (animated groups) or the app's own point data (geometric groups)."""
    from PIL import Image, ImageDraw
    from lightelf.program import catalogue

    _, group, picture = motion.split()[:3]
    picture = int(picture)
    thumb = PROGRAM_THUMBS / f"{group}_{picture:03d}.jpg"
    if thumb.exists():
        src = Image.open(thumb).convert("RGB")
        side = min(src.size)
        left = (src.width - side) // 2
        return src.crop((left, 0, left + side, side)).resize((tile, tile))
    img = Image.new("RGB", (tile, tile), (0, 0, 0))
    rgb = {1: (255, 40, 40), 2: (40, 255, 40), 3: (60, 90, 255), 4: (255, 240, 40), 5: (40, 240, 255),
           6: (220, 60, 255), 7: (255, 255, 255)}
    try:
        pts = catalogue()[group]["graphics"][picture]
    except FileNotFoundError:   # point data not installed: a labelled blank tile
        ImageDraw.Draw(img).text((8, tile // 2), f"(no point data: {group} #{picture})", fill=(140, 140, 140))
        return img
    f = lambda p: ((p[0] + 420) / 840 * tile, (420 - p[1]) / 840 * tile)
    d = ImageDraw.Draw(img)
    for a, b in zip(pts, pts[1:]):
        if b[2]:
            d.line([f(a), f(b)], fill=rgb.get(b[2], (200, 200, 200)), width=2)
    return img
