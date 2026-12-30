from PIL import Image

from webtoon_slicer import slice_image
from webtoon_slicer.__main__ import main


def _tall_page(path, w=1600, h=3000):
    Image.new("RGB", (w, h), (30, 30, 40)).save(path)


def test_directory_slices_in_filename_order(tmp_path, capsys):
    for name in ("ep03.jpeg", "ep01.PNG", "ep02.jpg", "skip.gif"):
        _tall_page(tmp_path / name, 12, 18)
    (tmp_path / "folder.png").mkdir()
    out = tmp_path / "out"
    assert main([str(tmp_path), str(out), "--width", "6", "--max-height", "5", "--format", "PNG"]) == 0

    expected = [
        out / episode / filename
        for episode in ("ep01", "ep02", "ep03")
        for filename in ("slice_001.png", "slice_002.png")
    ]
    assert capsys.readouterr().out.splitlines() == [
        line
        for first, last in zip(expected[::2], expected[1::2])
        for line in (str(first), str(last), f"2 slice(s) written to {first.parent}")
    ]
    for path in expected:
        with Image.open(path) as im:
            assert im.size == (6, 5 if path.stem == "slice_001" else 4)


def test_directory_with_duplicate_stems_writes_nothing(tmp_path, capsys):
    for name in ("ep01.png", "ep02.jpg", "ep02.png"):
        _tall_page(tmp_path / name, 12, 18)
    out = tmp_path / "out"
    assert main([str(tmp_path), str(out)]) == 2
    assert "ep02" in capsys.readouterr().err
    assert not out.exists()


def test_directory_without_pages(tmp_path, capsys):
    assert main([str(tmp_path), str(tmp_path / "out")]) == 2
    assert "no images" in capsys.readouterr().err


def test_single_file_still_writes_directly_to_output(tmp_path, capsys):
    src = tmp_path / "episode.png"
    _tall_page(src, 12, 18)
    out = tmp_path / "out"
    assert main([str(src), str(out), "--width", "12"]) == 0
    assert (out / "slice_001.jpg").is_file()
    assert capsys.readouterr().out.splitlines() == [
        str(out / "slice_001.jpg"), f"1 slice(s) written to {out}",
    ]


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
