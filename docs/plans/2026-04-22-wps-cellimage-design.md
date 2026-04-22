# WPS Cell Image Embedder Design

**Date:** 2026-04-22  
**Status:** Approved by user ("可以")

## 1. Goals
- Build a stable Python package that embeds WPS in-cell images by editing OOXML parts directly.
- Provide clear API + CLI with validation and predictable behavior.
- Make repository ready for PyPI and GitHub CI release workflows.

## 2. Non-goals
- Full Microsoft Excel native in-cell image compatibility.
- Image resizing by pixel-level rendering engine.

## 3. Architecture
- `api.py`: public functions `embed_image` and `embed_images`.
- `package.py`: OOXML zip read/write helpers and path normalization.
- `xml_parts.py`: content types, workbook rels, cellimages parts manipulation.
- `worksheet.py`: cell reference parsing and worksheet formula insertion.
- `models.py`: request models and options.
- `errors.py`: explicit exception hierarchy.
- `cli.py`: thin command wrapper.

## 4. Data flow
1. Validate input workbook/images/cell refs.
2. Read `.xlsx` zip into an in-memory part map.
3. Locate worksheet by name through workbook relationships.
4. Ensure `[Content_Types].xml` override and workbook cellimage relationship.
5. Ensure `xl/cellimages.xml` and `xl/_rels/cellimages.xml.rels`.
6. Add media part + rel + cellImage entry + sheet formula for each target cell.
7. Write resulting package atomically to output path.

## 5. Stability choices
- Strict cell ref parser (`A1` style only, positive row index).
- Deterministic id allocation from existing package state.
- Centralized namespace and XML helper functions.
- Domain-specific exceptions for caller-friendly failure handling.

## 6. Testing strategy
- Unit tests for cell parser and XML mutations.
- Integration tests that generate a minimal workbook zip fixture and verify:
  - created/updated parts
  - formula placement
  - media relationship correctness
  - batch insertion behavior

## 7. Release strategy
- `pyproject.toml` with console script entry point.
- README usage examples + compatibility note.
- GitHub Action for lint/test/build.
- Start version `0.1.0`.
