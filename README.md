# webtoon-slicer

Slice tall webcomic pages into platform-ready uploads — no more cutting
episodes apart by hand in an image editor.

Vertical-scroll platforms like **WEBTOON Canvas** require images
**800 px wide** and at most **1280 px tall**. Creators export one very
tall page, then slice it manually. `webtoon-slicer` does it in one
command:

```bash
pip install webtoon-slicer
webtoon-slicer episode1_tall.png out/
# out/slice_001.jpg, out/slice_002.jpg, ... ready to upload in order
```

To slice a whole folder, pass it in place of the image:

```bash
webtoon-slicer season/ out/
# season/ep01.png -> out/ep01/slice_001.jpg, ...
# season/ep02.jpg -> out/ep02/slice_001.jpg, ...
```

The CLI processes PNG, JPG and JPEG files in filename order, without recursing.
Use unique names before the extension (ignoring case): for example,
`ep01.png` and `ep01.jpg` would share a folder, so the command stops before
writing any slices. The same options apply to each page.

Or from Python:

```python
from webtoon_slicer import slice_image
paths = slice_image("episode1_tall.png", "out/")
```

## Why this exists

Built by a working WEBTOON Canvas creator (Island of Dead) who slices an
episode every week. The tool does exactly one job, fast and losslessly:

- Resizes to the platform width (default 800 px), preserving aspect ratio
- Cuts into slices no taller than the platform limit (default 1280 px)
- Numbers slices in reading order, zero-padded, ready for bulk upload

## Options

| Flag | Default | Meaning |
|---|---|---|
| `--width` | 800 | Target width in px |
| `--max-height` | 1280 | Maximum slice height in px |
| `--format` | JPEG | `JPEG` or `PNG` output |

## Roadmap

- [ ] Smart cuts that avoid slicing through speech balloons / faces
- [x] Batch mode for a whole season folder
- [ ] Thumbnail + series-banner presets
- [ ] Tapas / GlobalComix size presets

Contributions welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Good first issues are labelled in the tracker.

## License

MIT — see [LICENSE](LICENSE).
