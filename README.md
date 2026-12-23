# 算术张量几何（中文版）

本仓库是 *Arithmetic Tensor Geometry*（`atg.pdf`）的中文翻译工程，版式（封面、目录、章首页、页眉页脚、开本与字号）与原版逐项对齐。

- 原文：`atg.pdf`（114 页，6.8in × 9.6in 开本，11pt `book`，双面）
- 书名译名：《算术张量几何：限制、距离与可除性》
- 译文格式：LaTeX（XeLaTeX 编译，中文宋体 Songti SC + Latin Modern / Computer Modern 数学字体）

## 目录结构

```
atg-cn/
├── atg.pdf                     # 英文原文（不修改）
├── main.tex                    # 主文档：封面 → 目录 → 各章 → 各节
├── Makefile                    # make pdf / assets / extract / clean
├── glossary.md                 # 中英术语对照表
├── tex/
│   ├── preamble.tex            # 版式：纸张、页边距、字体、页眉页脚、定理环境、目录与章首页宏
│   └── cover.tex               # 封面（复刻原版：深蓝底、米白标题、金色副标题、Tr 三角网格）
├── assets/
│   ├── cover-lattice.pdf       # 封面 Tr 三角网格（自原版第 1 页矢量裁剪）
│   └── chapter-lattice.pdf     # 章首页小号 Tr 网格（自原版第 3 页矢量裁剪）
├── scripts/
│   ├── extract.py              # 从 PDF 抽取英文原文
│   └── extract_art.py          # 从 PDF 提取矢量装饰 → assets/
├── src/
│   ├── en/00-restriction.md    # 第 0 节英文原文（对照用）
│   └── zh/00-restriction.tex   # 第 0 节中文译文（LaTeX）
└── build/
    └── atg-zh.pdf              # 构建产物
```

## 与原版对齐的版式参数

| 项目 | 取值（与原版 `atg.pdf` 一致） |
| --- | --- |
| 开本 | 489.6bp × 691.2bp（6.8in × 9.6in） |
| 版心 | 双面：内侧 66.6bp，外侧 61.2bp，版心宽 361.8bp，高 561.6bp |
| 正文字号 / 行距 | 11pt（10.91bp）/ 基线间距 14.5bp，段首缩进 14.7bp |
| 页眉 | 偶数页：页码居左、书名居右；奇数页：节标题（`0. 限制问题`）居左、页码居右；无横线 |
| 页脚 | 目录页与章首页的页码居中；章首页不显示页码 |
| 章首页 | 小号章号「第一章」+ `\Huge` 章标题 + 小号 Tr 网格 + 节列表（`§0 限制问题 …… 页码`） |
| 目录 | 标题「目录」（`\Large\bfseries`，居左）；章条目加粗无点线，节条目缩进 + 点线引导，页码右对齐 |
| 节编号 | 全书连续：§0–§17（跨章不重置） |
| 条目编号 | `节号.序号`（0.1、0.2……）；「观察 / 注记 / 例 / 问题」正文正体，「命题」正文斜体，证明以“证明.”起、`□` 止 |
| 封面 | 深蓝底 `#10243B`、米白标题 `#FFF9EB`、金色副标题 `#EBC886`、Tr 三角网格、金色短线与重译声明 |

## 翻译约定

- 保留原文的编号体系（§0、0.1、0.2……）与命题/证明等结构。
- 数学符号、公式与变量名保持原样（原文中 $\mathbf{C}$、$\mathbf{Z}$、$\mathbf{1}$ 为粗体，不改为 `\mathbb`）。
- 每节英文原文与中文译文使用相同文件名（`NN-slug`）；英文为 `.md` 对照，中文为 `.tex` 正文。
- 术语以 `glossary.md` 为准；交叉引用译为「问题 0.5」「命题 0.6」「§7」等。

## 进度

| 章节 | 英文源 | 中文译文 |
| --- | --- | --- |
| 封面 / 目录 / 章首页版式 | — | ✅ |
| §0 限制问题（A problem of restriction） | ✅ | ✅ |
| §1–§17、习题与解答 | ⬜ | ⬜ |

## 使用

```bash
make assets    # 从 atg.pdf 提取矢量装饰（已随仓库提交，一般无需运行）
make pdf       # 用 latexmk + XeLaTeX 生成 build/atg-zh.pdf
make extract   # 从 atg.pdf 抽取英文原文到 src/en/
make clean     # 清理 build/
```

依赖：TeX Live（`xelatex`、`latexmk`、`ctex`/`xeCJK`、`tikz`、`tocloft`、`fancyhdr`、`amsthm`）与系统字体 *Songti SC*（macOS 自带）；`make extract` / `make assets` 需要 `uv`（自动准备 PyMuPDF）。

后续每节只需新增 `src/zh/NN-slug.tex`，在 `main.tex` 中按序 `\input`，并在 `\atgchapter{...}{...}{...}` 的节列表里追加 `\atgsectionentry{序号}{标题}{标签}` 即可；目录会自动更新（latexmk 自动多轮编译）。
