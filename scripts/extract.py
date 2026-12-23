#!/usr/bin/env python3
"""从 atg.pdf 抽取英文原文，按节切分到 src/en/。

用法:  uv run --with pymupdf python scripts/extract.py
"""

from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "atg.pdf"
OUT = ROOT / "src" / "en"

# 各节对应的 PDF 页码 (1-indexed, 含首尾)，依据目录与章节起始页整理。
SECTIONS = {
    "00-restriction": (4, 10),
    "01-tensors": (11, 23),
    "02-partitions": (24, 26),
    "03-addition-by-local-maps": (27, 29),
    "04-width-cut-ranks": (30, 32),
    "05-asymptotic-spectrum": (33, 36),
    "06-transport-copying-entropy": (37, 42),
    "07-choice-of-triangle": (43, 47),
    "08-determinant-two-bounds": (49, 52),
    "09-planar-inequality": (53, 56),
    "10-modular-comparison": (57, 60),
    "11-trace-polynomial": (61, 64),
    "12-slice-rank": (65, 68),
    "13-heights": (69, 74),
    "14-logarithms-regulators": (76, 82),
    "15-radicals": (83, 85),
    "16-prime-sums": (86, 89),
    "17-periods": (90, 94),
    "exercises": (95, 102),
    "solutions": (103, 112),
    "sources": (113, 114),
}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF)
    total = doc.page_count
    print(f"{PDF.name}: {total} 页")
    for name, (start, end) in SECTIONS.items():
        pages = []
        for p in range(start - 1, min(end, total)):
            pages.append(f"<!-- PDF page {p + 1} -->\n\n" + doc[p].get_text("text"))
        target = OUT / f"{name}.txt"
        target.write_text("\n\n".join(pages), encoding="utf-8")
        print(f"  抽取 {name}: p.{start}-{end} -> {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
