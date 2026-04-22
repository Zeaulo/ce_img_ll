# ce_img_ll

English version: [README_en.md](README_en.md)

`ce_img_ll` 通过修改 XLSX 底层 OOXML 部件，把图片以 WPS 单元格内图片（`DISPIMG` + `cellimages.xml`）方式写入指定单元格。

## 功能特性
- 统一接口 `insert_image`。
- 统一输入方式：`position_image_map=[{"row":..., "col":..., "img_path":...}]`。
- 不依赖 `pathlib.Path`，字符串路径可直接使用。
- 保留工作簿结构，输出采用原子写入。

## 安装

```bash
pip install -i https://pypi.org/simple ce-img-ll --upgrade
```

## Python 用法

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

## CLI 用法

```bash
ce-img-ll --source-xlsx input.xlsx --output-xlsx out.xlsx --sheet Sheet1 --rc 1,2=a.png --rc 1,3=b.png
```

## 兼容性
- 本库实现的是 WPS 专有单元格图片机制。
- 在 Microsoft Excel 中可能显示为公式文本或部分兼容。
