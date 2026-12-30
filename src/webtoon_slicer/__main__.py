"""Command line: python -m webtoon_slicer page.png out/ [--width 800]"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .slicer import MAX_HEIGHT, TARGET_WIDTH, slice_image


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        prog="webtoon-slicer",
        description="Slice a tall webcomic page into platform-ready uploads.",
    )
    p.add_argument("source", type=Path, help="Tall page image or folder of pages (PNG/JPEG)")
    p.add_argument("out_dir", type=Path, help="Where to write the slices")
    p.add_argument("--width", type=int, default=TARGET_WIDTH)
    p.add_argument("--max-height", type=int, default=MAX_HEIGHT)
    p.add_argument("--format", choices=["JPEG", "PNG"], default="JPEG")
    args = p.parse_args(argv)

    if not args.source.is_dir():
        return _slice_page(args.source, args.out_dir, args)

    pages = sorted(
        path for path in args.source.iterdir()
        if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg"}
    )
    if not pages:
        print(f"error: no images in {args.source}", file=sys.stderr)
        return 2
    seen = set()
    for page in pages:
        stem = page.stem.casefold()
        if stem in seen or stem in {".", ".."}:
            print(f"error: rename {page.name} to give it a unique output folder", file=sys.stderr)
            return 2
        seen.add(stem)

    for page in pages:
        status = _slice_page(page, args.out_dir / page.stem, args)
        if status:
            return status
    return 0


def _slice_page(source: Path, out_dir: Path, args: argparse.Namespace) -> int:
    if not source.is_file():
        print(f"error: no such file: {source}", file=sys.stderr)
        return 2
    paths = slice_image(
        source,
        out_dir,
        width=args.width,
        max_height=args.max_height,
        image_format=args.format,
    )
    for path in paths:
        print(path)
    print(f"{len(paths)} slice(s) written to {out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
