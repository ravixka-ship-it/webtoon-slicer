# Contributing

Thanks for helping webcomic creators ship faster.

## Setup

```bash
git clone https://github.com/ravixka-ship-it/webtoon-slicer
cd webtoon-slicer
pip install -e .
python -m pytest
```

## Good first contributions

- A size preset for another platform (Tapas, GlobalComix, WebComics)
- Tests for edge cases (exact-fit pages, very short pages, PNG alpha)
- Docs translations (Sinhala, Japanese, Spanish especially welcome)
- The roadmap items in README.md

## Rules

- Keep the tool dependency-light (Pillow only, for now).
- Every behaviour change needs a test.
- Be kind in reviews; many contributors are artists first, coders second.
