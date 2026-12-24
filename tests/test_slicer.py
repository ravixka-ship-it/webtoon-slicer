from PIL import Image

from webtoon_slicer import slice_image


def _tall_page(path, w=1600, h=3000):
    Image.new("RGB", (w, h), (30, 30, 40)).save(path)


def test_slices_meet_platform_limits(tmp_path):
    src = tmp_path / "page.png"
    _tall_page(src)
    out = slice_image(src, tmp_path / "out")
    assert len(out) == 2  # 3000px tall at 800 wide -> 1500 -> 1280 + 220
    for p in out:
        with Image.open(p) as im:
            assert im.width == 800
            assert im.height <= 1280


def test_exact_fit_is_one_slice(tmp_path):
    src = tmp_path / "page.png"
    Image.new("RGB", (800, 1280), (10, 10, 10)).save(src)
    out = slice_image(src, tmp_path / "out")
    assert len(out) == 1


def test_lower_quality_produces_smaller_file(tmp_path):
    # A noisy image compresses better at lower quality.
    import random

    random.seed(42)
    src = tmp_path / "noisy.png"
    im = Image.new("RGB", (800, 1280))
    pixels = im.load()
    for y in range(1280):
        for x in range(800):
            pixels[x, y] = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
    im.save(src)

    low = slice_image(src, tmp_path / "low", quality=10)
    high = slice_image(src, tmp_path / "high", quality=95)
    assert low[0].stat().st_size < high[0].stat().st_size
