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
    for name, (pno, x0, y0, x1, y1) in CLIPS.items():
        rect = pymupdf.Rect(x0, y0, x1, y1)
        # 只保留裁剪区域内的矢量网格：先删除裁剪区外的文字。
        # show_pdf_page(clip=...) 只是设置视觉裁剪，原页面的文字对象和字体
        # 仍会留在内容流中，导致成品 PDF 文本层混入原版英文且体积膨胀。
        src = pymupdf.open(PDF)
        page = src[pno]
        r = page.rect
        outside = [
            pymupdf.Rect(r.x0, r.y0, r.x1, y0),
            pymupdf.Rect(r.x0, y1, r.x1, r.y1),
            pymupdf.Rect(r.x0, y0, x0, y1),
            pymupdf.Rect(x1, y0, r.x1, y1),
        ]
        for clip_rect in outside:
            if clip_rect.width > 0 and clip_rect.height > 0:
                page.add_redact_annot(clip_rect)
        page.apply_redactions(
            images=pymupdf.PDF_REDACT_IMAGE_NONE,
            graphics=pymupdf.PDF_REDACT_LINE_ART_NONE,
            text=pymupdf.PDF_REDACT_TEXT_REMOVE,
        )
        doc = pymupdf.open()
        out_page = doc.new_page(width=rect.width, height=rect.height)
        out_page.show_pdf_page(out_page.rect, src, pno, clip=rect)
        target = OUT / f"{name}.pdf"
        doc.save(target)
        print(f"  提取 {name}: p.{pno + 1} clip={tuple(rect)} -> {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
