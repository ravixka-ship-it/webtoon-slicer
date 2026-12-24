"""webtoon-slicer: slice tall webcomic pages into platform-ready uploads."""

from .slicer import MAX_HEIGHT, TARGET_WIDTH, slice_image

__all__ = ["MAX_HEIGHT", "TARGET_WIDTH", "slice_image"]
__version__ = "0.1.0"
