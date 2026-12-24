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
    p.add_argument("source", type=Path, help="Tall page image (PNG/JPEG)")
    p.add_argument("out_dir", type=Path, help="Where to write the slices")
    p.add_argument("--width", type=int, default=TARGET_WIDTH)
    p.add_argument("--max-height", type=int, default=MAX_HEIGHT)
    p.add_argument("--format", choices=["JPEG", "PNG"], default="JPEG")
    p.add_argument(
        "--quality",
        type=int,
        default=92,
        metavar="1-95",
        help="JPEG quality 1-95 (default: 92)",
    )
    args = p.parse_args(argv)

    if not args.source.is_file():
        print(f"error: no such file: {args.source}", file=sys.stderr)
        return 2
    if args.quality < 1 or args.quality > 95:
        print(f"error: --quality must be between 1 and 95, got {args.quality}", file=sys.stderr)
        return 2
    paths = slice_image(
        args.source,
        args.out_dir,
        width=args.width,
        max_height=args.max_height,
        image_format=args.format,
        quality=args.quality,
    )
    for path in paths:
        print(path)
    print(f"{len(paths)} slice(s) written to {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
