from __future__ import annotations

import pytest
from xml.etree import ElementTree as ET

from ce_img_ll.constants import NS_MAIN, qn
from ce_img_ll.errors import InvalidCellReferenceError
from ce_img_ll.worksheet import parse_cell_ref, row_col_to_cell_ref, set_dispimg_formula


def test_parse_cell_ref_valid() -> None:
    assert parse_cell_ref("a1") == ("A", 1)
    assert parse_cell_ref("XFD1048576") == ("XFD", 1048576)


@pytest.mark.parametrize("value", ["", "A0", "1A", "AAAA1", "A-1", "A 1", "A1048577"])
def test_parse_cell_ref_invalid(value: str) -> None:
    with pytest.raises(InvalidCellReferenceError):
        parse_cell_ref(value)


def test_row_col_to_cell_ref() -> None:
    assert row_col_to_cell_ref(1, 1) == "A1"
    assert row_col_to_cell_ref(3, 3) == "C3"
    assert row_col_to_cell_ref(1048576, 16384) == "XFD1048576"


@pytest.mark.parametrize("row,col", [(0, 1), (1, 0), (1048577, 1), (1, 16385)])
def test_row_col_to_cell_ref_invalid(row: int, col: int) -> None:
    with pytest.raises(InvalidCellReferenceError):
        row_col_to_cell_ref(row, col)


def test_set_dispimg_formula_creates_cell() -> None:
    root = ET.fromstring(
        f"<worksheet xmlns=\"{NS_MAIN}\"><sheetData/></worksheet>"
    )
    set_dispimg_formula(root, "B2", "ID_TEST")

    cell = root.find(f".//{qn(NS_MAIN, 'c')}[@r='B2']")
    assert cell is not None
    assert cell.attrib.get("t") == "str"
    assert cell.find(qn(NS_MAIN, "f")).text == '_xlfn.DISPIMG("ID_TEST",1)'
    assert cell.find(qn(NS_MAIN, "v")).text == '=DISPIMG("ID_TEST",1)'
