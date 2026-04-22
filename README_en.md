# ce_img_ll

中文说明: [README.md](README.md)

`ce_img_ll` inserts images into XLSX cells using WPS in-cell image mechanics (`DISPIMG` + `cellimages.xml`) by editing OOXML parts directly.

## Features
- Unified API: `insert_image`.
- Unified input structure: `position_image_map=[{"row":..., "col":..., "img_path":...}]`.
- No `pathlib.Path` requirement for callers; plain string paths are supported.
- Preserves workbook structure and writes output atomically.

## Installation

```bash
pip install -i https://pypi.org/simple ce-img-ll --upgrade
```

## Python Usage

```python
from ce_img_ll import insert_image

insert_image(
    source_xlsx="./input.xlsx",
    output_xlsx="./output.xlsx",
    sheet_name="Sheet1",
    position_image_map=[
        {"row": 1, "col": 2, "img_path": "a.png"},
        {"row": 1, "col": 3, "img_path": "b.png"},
    ],
)
```

## CLI Usage

```bash
ce-img-ll --source-xlsx input.xlsx --output-xlsx out.xlsx --sheet Sheet1 --rc 1,2=a.png --rc 1,3=b.png
```

## Compatibility
- This package implements WPS-specific in-cell image behavior.
- In Microsoft Excel, results may appear as formula text or partially compatible rendering.
