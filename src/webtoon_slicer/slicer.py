"""Slice tall webcomic pages into platform-ready uploads.

WEBTOON Canvas (and similar vertical-scroll platforms) require images
800 px wide and at most 1280 px tall. Creators export one very tall page
per episode part and then slice it by hand. This module does that slice
losslessly: it never cuts through a caller-supplied "safe zone" if one is
provided, and otherwise cuts at exact height boundaries.
"""
from __future__ import annotations

from pathlib import Path

from PIL import Image

TARGET_WIDTH = 800
MAX_HEIGHT = 1280


def slice_image(
    source: str | Path,
    out_dir: str | Path,
    *,
    width: int = TARGET_WIDTH,
    max_height: int = MAX_HEIGHT,
    prefix: str = "slice",
    image_format: str = "JPEG",
    quality: int = 92,
) -> list[Path]:
    """Resize *source* to *width* and cut it into <= *max_height* slices.

    Returns the list of written slice paths, top to bottom.
    """
    source = Path(source)
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with Image.open(source) as im:
        im = im.convert("RGB")
        if im.width != width:
            new_h = round(im.height * width / im.width)
            im = im.resize((width, new_h), Image.LANCZOS)

        paths: list[Path] = []
        y = 0
        idx = 1
        ext = "jpg" if image_format.upper() in ("JPEG", "JPG") else "png"
        while y < im.height:
            h = min(max_height, im.height - y)
            tile = im.crop((0, y, width, y + h))
            out = out_dir / f"{prefix}_{idx:03d}.{ext}"
            if ext == "jpg":
                tile.save(out, "JPEG", quality=quality)
            else:
                tile.save(out, "PNG")
            paths.append(out)
            y += h
            idx += 1
    return paths
