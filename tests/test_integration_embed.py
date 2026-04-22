from __future__ import annotations

import zipfile
from pathlib import Path

from ce_img_ll.api import insert_image
from ce_img_ll.constants import NS_MAIN, NS_REL_PKG, qn
from ce_img_ll.xml_parts import parse_xml_bytes


def test_insert_image_single_mapping_by_row_col(minimal_xlsx: Path, tiny_png: Path, run_dir: Path) -> None:
    output = run_dir / "output.xlsx"
    insert_image(
        source_xlsx=str(minimal_xlsx),
        output_xlsx=str(output),
        sheet_name="Sheet1",
        position_image_map=[{"row": 3, "col": 3, "img_path": str(tiny_png)}],
    )

    with zipfile.ZipFile(output, "r") as zf:
        names = set(zf.namelist())
        assert "xl/cellimages.xml" in names
        assert "xl/_rels/cellimages.xml.rels" in names
        assert any(name.startswith("xl/media/image") for name in names)

        sheet = parse_xml_bytes(zf.read("xl/worksheets/sheet1.xml")).getroot()
        cell = sheet.find(f".//{qn(NS_MAIN, 'c')}[@r='C3']")
        assert cell is not None
        assert cell.find(qn(NS_MAIN, "f")).text.startswith('_xlfn.DISPIMG("ID_')

        rels = parse_xml_bytes(zf.read("xl/_rels/cellimages.xml.rels")).getroot()
        assert any(
            rel.attrib.get("Type", "").endswith("/image")
            for rel in rels.findall(qn(NS_REL_PKG, "Relationship"))
        )


def test_insert_image_batch_by_row_col(minimal_xlsx: Path, tiny_png: Path, run_dir: Path) -> None:
    output = run_dir / "batch.xlsx"
    second = run_dir / "second.png"
    second.write_bytes(tiny_png.read_bytes())

    insert_image(
        source_xlsx=str(minimal_xlsx),
        output_xlsx=str(output),
        sheet_name="Sheet1",
        position_image_map=[
            {"row": 1, "col": 1, "img_path": str(tiny_png)},
            {"row": 2, "col": 2, "img_path": str(second)},
        ],
    )

    with zipfile.ZipFile(output, "r") as zf:
        names = [n for n in zf.namelist() if n.startswith("xl/media/image")]
        assert len(names) == 2
