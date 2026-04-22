# WPS Cell Image Embedder Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Refactor the current single-file script into a stable, testable Python package suitable for PyPI and GitHub release.

**Architecture:** Build a layered package with public API, OOXML package helpers, XML part editors, and worksheet mutation logic. Keep business logic side-effect-free except for final write step, and expose a thin CLI wrapper around API functions.

**Tech Stack:** Python 3.10+, xml.etree.ElementTree, zipfile, pathlib, pytest

---

### Task 1: Create package skeleton and move constants/models/errors

**Files:**
- Create: `src/wpscellimg/__init__.py`
- Create: `src/wpscellimg/constants.py`
- Create: `src/wpscellimg/models.py`
- Create: `src/wpscellimg/errors.py`

**Step 1: Write the failing test**
- Add import test to verify package imports and version symbols.

**Step 2: Run test to verify it fails**
- Run: `pytest tests/test_smoke.py -v`

**Step 3: Write minimal implementation**
- Add namespace constants, dataclasses, and custom exception classes.

**Step 4: Run test to verify it passes**
- Run: `pytest tests/test_smoke.py -v`

**Step 5: Commit**
- `git add src/wpscellimg tests/test_smoke.py`
- `git commit -m "feat: initialize package skeleton"`

### Task 2: Extract worksheet logic with strict cell parsing

**Files:**
- Create: `src/wpscellimg/worksheet.py`
- Test: `tests/test_worksheet.py`

**Step 1: Write the failing test**
- Add tests for valid and invalid cell refs and formula insertion.

**Step 2: Run test to verify it fails**
- Run: `pytest tests/test_worksheet.py -v`

**Step 3: Write minimal implementation**
- Implement strict parser and `set_dispimg_formula`.

**Step 4: Run test to verify it passes**
- Run: `pytest tests/test_worksheet.py -v`

**Step 5: Commit**
- `git add src/wpscellimg/worksheet.py tests/test_worksheet.py`
- `git commit -m "feat: add worksheet parsing and formula mutation"`

### Task 3: Extract OOXML package and XML parts mutators

**Files:**
- Create: `src/wpscellimg/package.py`
- Create: `src/wpscellimg/xml_parts.py`
- Test: `tests/test_xml_parts.py`

**Step 1: Write the failing test**
- Add tests for ensuring content types, rels, and cellimages parts.

**Step 2: Run test to verify it fails**
- Run: `pytest tests/test_xml_parts.py -v`

**Step 3: Write minimal implementation**
- Implement zip read/write helpers and XML mutation functions.

**Step 4: Run test to verify it passes**
- Run: `pytest tests/test_xml_parts.py -v`

**Step 5: Commit**
- `git add src/wpscellimg tests/test_xml_parts.py`
- `git commit -m "feat: add package and xml part editors"`

### Task 4: Implement public API and CLI

**Files:**
- Create: `src/wpscellimg/api.py`
- Create: `src/wpscellimg/cli.py`
- Create: `src/wpscellimg/__main__.py`
- Modify: `src/wpscellimg/__init__.py`
- Test: `tests/test_integration_embed.py`

**Step 1: Write the failing test**
- Add integration test for single and batch embed operations.

**Step 2: Run test to verify it fails**
- Run: `pytest tests/test_integration_embed.py -v`

**Step 3: Write minimal implementation**
- Implement orchestration logic and command-line entrypoints.

**Step 4: Run test to verify it passes**
- Run: `pytest tests/test_integration_embed.py -v`

**Step 5: Commit**
- `git add src/wpscellimg tests/test_integration_embed.py`
- `git commit -m "feat: add API orchestration and CLI"`

### Task 5: Add packaging and project docs for release

**Files:**
- Create: `pyproject.toml`
- Create: `README.md`
- Create: `LICENSE`
- Create: `.github/workflows/ci.yml`
- Create: `tests/conftest.py`

**Step 1: Write the failing test**
- Add smoke test for CLI import and package metadata.

**Step 2: Run test to verify it fails**
- Run: `pytest -q`

**Step 3: Write minimal implementation**
- Add metadata, README usage, CI and license.

**Step 4: Run test to verify it passes**
- Run: `pytest -q`

**Step 5: Commit**
- `git add pyproject.toml README.md LICENSE .github/workflows/ci.yml tests`
- `git commit -m "chore: prepare package for pypi and github"`
