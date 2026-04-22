from __future__ import annotations

import argparse
from pathlib import Path

from .api import insert_image


def _parse_rc(value: str) -> dict[str, object]:
    if "=" not in value:
        raise argparse.ArgumentTypeError("rc must be formatted as ROW,COL=PATH")
    left, image = value.split("=", 1)
    if "," not in left:
        raise argparse.ArgumentTypeError("rc must be formatted as ROW,COL=PATH")
    row_text, col_text = left.split(",", 1)
    try:
        row = int(row_text.strip())
        col = int(col_text.strip())
    except ValueError as exc:
        raise argparse.ArgumentTypeError("ROW and COL must be integers") from exc
    if row < 1 or col < 1:
        raise argparse.ArgumentTypeError("ROW and COL must be >= 1")
    return {"row": row, "col": col, "img_path": image.strip()}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Insert WPS in-cell images into an existing xlsx file.")
    parser.add_argument("--source-xlsx", type=Path, required=True, help="Source xlsx path")
    parser.add_argument("--output-xlsx", type=Path, required=True, help="Output xlsx path")
    parser.add_argument("--sheet", required=True, help="Target sheet name")
    parser.add_argument(
        "--rc",
        type=_parse_rc,
        action="append",
        required=True,
        help="ROW,COL=IMAGE_PATH, e.g. --rc 1,2=a.png --rc 1,3=b.png",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    insert_image(
        source_xlsx=args.source_xlsx,
        output_xlsx=args.output_xlsx,
        sheet_name=args.sheet,
        position_image_map=args.rc,
    )

    print(f"Done: {args.output_xlsx}")
    return 0
