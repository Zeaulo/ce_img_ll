# Changelog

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
