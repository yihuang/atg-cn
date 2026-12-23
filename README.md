# 算术张量几何（中文版）

*Arithmetic Tensor Geometry*（`atg.pdf`）的中文翻译工程，译名《算术张量几何：限制、距离与可除性》。

- 原文：`atg.pdf`
- 译文：LaTeX（XeLaTeX 编译）
- 术语表：`glossary.md`
- 翻译约定：见 `AGENTS.md`

## 进度

| 章节 | 英文源 | 中文译文 |
| --- | --- | --- |
| 封面 / 目录 / 章首页版式 | — | ✅ |
| §0 限制问题（A problem of restriction） | ✅ | ✅ |
| §1 张量与局部映射（Tensors and local maps） | ✅ | ✅ |
| §2 分拆能检测到什么（What a partition detects） | ✅ | ✅ |
| §3 用局部映射相加（Addition by local maps） | ✅ | ✅ |
| §4 宽度与割秩积分（Width and the integral of cut ranks） | ✅ | ✅ |
| §5 渐近谱（The asymptotic spectrum） | ✅ | ✅ |
| §6 传输、复制与熵（Transport, copying and entropy） | ✅ | ✅ |
| §7 三角形的选择（The choice of a triangle） | ✅ | ✅ |
| §8 具双界的行列式（A determinant with two bounds） | ✅ | ✅ |
| §9 平面不等式（The planar inequality） | ✅ | ✅ |
| §10 模比较（Modular comparison） | ✅ | ✅ |
| §11 迹与多项式参数化（Trace and polynomial parametrization） | ✅ | ✅ |
| §12 切片秩（Slice rank） | ✅ | ✅ |
| §13 高度与同时比较（Heights and simultaneous comparison） | ✅ | ✅ |
| §14 对数与调节子（Logarithms and regulators） | ✅ | ✅ |
| §15 根式与一个特殊位置（Radicals and a distinguished position） | ✅ | ✅ |
| §16 素数和与剩余类（Prime sums and residue classes） | ✅ | ✅ |
| §17 周期与多项式关系（Periods and polynomial relations） | ✅ | ✅ |
| 习题（Exercises） | ✅ | ✅ |
| 解答（Solutions） | ✅ | ✅ |
| 文献与记号（Sources and notation） | ✅ | ✅ |

## 使用

```bash
make assets    # 从 atg.pdf 提取矢量装饰（已随仓库提交，一般无需运行）
make pdf       # 用 latexmk + XeLaTeX 在根目录生成 atg-zh.pdf（中间文件留在 build/）
make extract   # 从 atg.pdf 抽取英文原文到 src/en/
make clean     # 清理 build/ 与 atg-zh.pdf
```

依赖：TeX Live（`xelatex`、`latexmk`、`ctex`/`xeCJK`、`tikz`、`tocloft`、`fancyhdr`、`amsthm`）与系统字体 *Songti SC*（macOS 自带）；`make extract` / `make assets` 需要 `uv`。
