from __future__ import annotations

from ce_img_ll import __version__, insert_image


def test_smoke_imports() -> None:
    assert __version__ == "0.2.0"
    assert callable(insert_image)
