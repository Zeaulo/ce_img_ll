# Changelog

## 0.4.0 - 2026-04-23
- Change `insert_image` input to a single unified shape:
  `position_image_map=[{"row": ..., "col": ..., "img_path": ...}, ...]`
- Remove public A1 and tuple-map input styles from API examples.
- Accept plain string file paths directly (`source_xlsx`, `output_xlsx`, `img_path`).
- Update CLI docs to focus on row/col usage.
- Update README files to align with the new API style.

## 0.3.0 - 2026-04-23
- Add preferred row/col mapping input via `position_image_map` in `insert_image`.
- Keep A1 `cell_image_map` as compatibility input.
- Update CLI to support preferred `--rc ROW,COL=IMAGE` plus compatibility `--pair CELL=IMAGE`.
- Split GitHub docs into `README.md` (Chinese) and `README_en.md` (English).
- Use `README_PYPI.md` as bilingual PyPI description.

## 0.2.0 - 2026-04-22
- Breaking change: switch public import path to `ce_img_ll`.
- Breaking change: remove single-cell API and expose only `insert_image` batch API.
- Rename runtime package directory from `wpscellimg` to `ce_img_ll`.
- Update CLI to batch-only `--pair CELL=IMAGE` mode.
- Update tests and README examples to new API/import path.

## 0.1.0 - 2026-04-22
- Refactor into package structure under `src/wpscellimg`.
- Add stable public API: `embed_image`, `embed_images`.
- Add CLI entrypoint `wpscellimg`.
- Add tests for parser, XML parts, and integration flow.
- Add project metadata and GitHub Actions CI.
