from __future__ import annotations

import argparse
from pathlib import Path

from .api import insert_image


def _parse_pair(value: str) -> tuple[str, Path]:
    if "=" not in value:
        raise argparse.ArgumentTypeError("pair must be formatted as CELL=PATH")
    cell, image = value.split("=", 1)
    if not cell.strip() or not image.strip():
        raise argparse.ArgumentTypeError("pair must be formatted as CELL=PATH")
    return cell.strip(), Path(image.strip())


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Insert WPS in-cell images into an existing xlsx file.")
    parser.add_argument("--source-xlsx", type=Path, required=True, help="Source xlsx path")
    parser.add_argument("--output-xlsx", type=Path, required=True, help="Output xlsx path")
    parser.add_argument("--sheet", required=True, help="Target sheet name")
    parser.add_argument(
        "--pair",
        type=_parse_pair,
        action="append",
        required=True,
        help="Repeated CELL=IMAGE_PATH, e.g. --pair A1=a.png --pair B2=b.png",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    mapping = {cell: path for cell, path in args.pair}
    insert_image(
        source_xlsx=args.source_xlsx,
        output_xlsx=args.output_xlsx,
        sheet_name=args.sheet,
        cell_image_map=mapping,
    )

    print(f"Done: {args.output_xlsx}")
    return 0
