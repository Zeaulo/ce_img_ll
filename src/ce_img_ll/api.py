from __future__ import annotations

import posixpath
from pathlib import Path
from typing import Any

from .constants import NS_MAIN, NS_REL_DOC, NS_REL_PKG, WORKBOOK_PART, WORKBOOK_RELS_PART, qn
from .errors import InvalidCellReferenceError, InvalidWorkbookError, SheetNotFoundError
from .package import OoxmlPackage
from .worksheet import row_col_to_cell_ref, set_dispimg_formula
from .xml_parts import (
    append_cellimage_with_media,
    ensure_cellimages_parts,
    ensure_content_type_cellimages,
    ensure_workbook_cellimages_rel,
    parse_xml_bytes,
    xml_to_bytes,
)


def _normalize_sheet_part(target: str) -> str:
    value = target.replace("\\", "/")
    if value.startswith("/"):
        value = value.lstrip("/")
    elif not value.startswith("xl/"):
        value = posixpath.normpath(posixpath.join("xl", value))
    if not value.startswith("xl/"):
        raise InvalidWorkbookError(f"Unsupported worksheet target: {target}")
    return value


def _sheet_part_from_name(entries: dict[str, bytes], sheet_name: str) -> str:
    if WORKBOOK_PART not in entries or WORKBOOK_RELS_PART not in entries:
        raise InvalidWorkbookError("Invalid xlsx: missing workbook parts")

    wb_tree = parse_xml_bytes(entries[WORKBOOK_PART])
    rel_tree = parse_xml_bytes(entries[WORKBOOK_RELS_PART])

    rel_root = rel_tree.getroot()
    rel_map = {
        rel.attrib["Id"]: rel.attrib["Target"]
        for rel in rel_root.findall(qn(NS_REL_PKG, "Relationship"))
        if "Id" in rel.attrib and "Target" in rel.attrib
    }

    wb_root = wb_tree.getroot()
    sheets = wb_root.find(qn(NS_MAIN, "sheets"))
    if sheets is None:
        raise InvalidWorkbookError("workbook.xml missing <sheets>")

    for sheet in sheets.findall(qn(NS_MAIN, "sheet")):
        if sheet.attrib.get("name") != sheet_name:
            continue
        rid = sheet.attrib.get(qn(NS_REL_DOC, "id"))
        if not rid or rid not in rel_map:
            raise InvalidWorkbookError(f"Sheet relationship missing for '{sheet_name}'")
        return _normalize_sheet_part(rel_map[rid])

    raise SheetNotFoundError(f"Sheet not found: {sheet_name}")


def _as_positive_int(raw: Any, key: str) -> int:
    if isinstance(raw, bool):
        raise InvalidCellReferenceError(f"{key} must be an integer >= 1")
    try:
        value = int(raw)
    except (TypeError, ValueError) as exc:
        raise InvalidCellReferenceError(f"{key} must be an integer >= 1") from exc
    if value < 1:
        raise InvalidCellReferenceError(f"{key} must be an integer >= 1")
    return value


def _normalize_position_image_map(position_image_map: list[dict[str, Any]]) -> dict[str, Path]:
    normalized: dict[str, Path] = {}

    for idx, item in enumerate(position_image_map):
        if not isinstance(item, dict):
            raise InvalidCellReferenceError(f"position_image_map[{idx}] must be a dict")

        if "row" not in item or "col" not in item or "img_path" not in item:
            raise InvalidCellReferenceError(
                f"position_image_map[{idx}] must include row, col, img_path"
            )

        row = _as_positive_int(item.get("row"), "row")
        col = _as_positive_int(item.get("col"), "col")
        img_path = Path(str(item.get("img_path")))
        if not img_path.exists():
            raise FileNotFoundError(f"Image not found for row={row}, col={col}: {img_path}")

        cell_ref = row_col_to_cell_ref(row=row, col=col)
        normalized[cell_ref] = img_path

    return normalized


def insert_image(
    source_xlsx: str | Path,
    output_xlsx: str | Path,
    sheet_name: str,
    position_image_map: list[dict[str, Any]],
) -> None:
    """
    Insert WPS in-cell images into an XLSX worksheet.

    Parameters:
    - source_xlsx/output_xlsx: file paths (str or Path)
    - sheet_name: target worksheet name
    - position_image_map: list like
      [{"row": 1, "col": 2, "img_path": "a.png"}, ...]
    """
    source_path = Path(source_xlsx)
    output_path = Path(output_xlsx)

    if not source_path.exists():
        raise FileNotFoundError(f"Source xlsx not found: {source_path}")

    normalized_map = _normalize_position_image_map(position_image_map)

    if not normalized_map:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_bytes(source_path.read_bytes())
        return

    pkg = OoxmlPackage.from_xlsx(source_path)
    entries = pkg.entries

    sheet_part = _sheet_part_from_name(entries, sheet_name)
    if sheet_part not in entries:
        raise InvalidWorkbookError(f"Worksheet part not found: {sheet_part}")

    ensure_content_type_cellimages(entries)
    ensure_workbook_cellimages_rel(entries)
    ensure_cellimages_parts(entries)

    sheet_tree = parse_xml_bytes(entries[sheet_part])
    sheet_root = sheet_tree.getroot()

    for cell_ref, image_path in normalized_map.items():
        image_id = append_cellimage_with_media(entries, image_path)
        set_dispimg_formula(sheet_root, cell_ref, image_id)

    entries[sheet_part] = xml_to_bytes(sheet_tree)
    pkg.write_xlsx(output_path)
