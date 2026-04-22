# Contributing

## Setup

```bash
python -m pip install -e .
pip install pytest
```

## Test

```bash
pytest
```

## Release
1. Update version in `pyproject.toml` and `src/wpscellimg/__init__.py`.
2. Update `CHANGELOG.md`.
3. Create git tag and publish from CI.
