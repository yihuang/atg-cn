SHELL := /bin/bash
.DEFAULT_GOAL := all

MAIN := main.tex
BUILD := build
JOB := atg-zh
JOBPDF := $(JOB).pdf
LATEXMK := latexmk -xelatex -interaction=nonstopmode -halt-on-error -outdir=$(BUILD) -jobname=$(JOB)

.PHONY: all pdf assets extract clean

$(BUILD):
	mkdir -p $(BUILD)

all: pdf

# 从 atg.pdf 中提取封面与章首页的 Tr 网格矢量装饰
assets: assets/cover-lattice.pdf
assets/cover-lattice.pdf: atg.pdf scripts/extract_art.py
	uv run --with pymupdf python scripts/extract_art.py

# 生成中文版 PDF（版式对齐原版 atg.pdf）
pdf: assets | $(BUILD)
	$(LATEXMK) $(MAIN)
	cp -f $(BUILD)/$(JOBPDF) $(JOBPDF)
	@echo "生成 $(JOBPDF)"

# 抽取英文原文（供翻译对照）
extract:
	uv run --with pymupdf python scripts/extract.py

clean:
	rm -rf $(BUILD) $(JOBPDF)
