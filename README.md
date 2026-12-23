# 算术张量几何（中文版）

*Arithmetic Tensor Geometry* 的中文翻译工程，译名《算术张量几何：限制、距离与可除性》。

- 原文：[realdavidfarrell.com/atg.pdf](https://realdavidfarrell.com/atg.pdf)（仓库内副本：`atg.pdf`）
- 译文：[atg-zh.pdf](https://github.com/yihuang/atg-cn/blob/main/atg-zh.pdf)（LaTeX / XeLaTeX 编译）
- 术语表：`glossary.md`
- 翻译约定：见 `AGENTS.md`

## 使用

```bash
make assets    # 从 atg.pdf 提取矢量装饰（已随仓库提交，一般无需运行）
make pdf       # 用 latexmk + XeLaTeX 在根目录生成 atg-zh.pdf（中间文件留在 build/）
make extract   # 从 atg.pdf 抽取英文原文到 src/en/
make clean     # 清理 build/ 与 atg-zh.pdf
```

依赖：TeX Live（`xelatex`、`latexmk`、`ctex`/`xeCJK`、`tikz`、`tocloft`、`fancyhdr`、`amsthm`）与系统字体 *Songti SC*（macOS 自带）；`make extract` / `make assets` 需要 `uv`。
