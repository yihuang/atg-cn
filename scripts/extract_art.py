#!/usr/bin/env python3
"""从 atg.pdf 中截取封面与章首页的 Tr 网格矢量装饰，输出为矢量 PDF。

用法:  uv run --with pymupdf python scripts/extract_art.py
"""

from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "atg.pdf"
OUT = ROOT / "assets"

# 原文中的裁剪区域（PDF 坐标，左上角为原点，单位 pt）
CLIPS = {
    # 封面 Tr 三角网格（含深蓝底色）
    "cover-lattice": (0, 138.0, 288.0, 358.0, 486.0),
    # 章首页的小号 Tr 三角网格
    "chapter-lattice": (2, 195.0, 282.0, 300.0, 372.0),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    src = pymupdf.open(PDF)
    for name, (pno, x0, y0, x1, y1) in CLIPS.items():
        rect = pymupdf.Rect(x0, y0, x1, y1)
        doc = pymupdf.open()
        page = doc.new_page(width=rect.width, height=rect.height)
        page.show_pdf_page(page.rect, src, pno, clip=rect)
        target = OUT / f"{name}.pdf"
        doc.save(target)
        print(f"  提取 {name}: p.{pno + 1} clip={tuple(rect)} -> {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
