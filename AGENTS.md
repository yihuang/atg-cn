# 翻译约定

- 保留原文的编号体系（§0、0.1、0.2……）与命题/证明等结构。
- 数学符号、公式与变量名保持原样（原文中 $\mathbf{C}$、$\mathbf{Z}$、$\mathbf{1}$ 为粗体，不改为 `\mathbb`）。
- 每节英文原文与中文译文使用相同文件名（`NN-slug`）；英文为 `.md` 对照，中文为 `.tex` 正文。
- 术语以 `glossary.md` 为准；交叉引用译为「问题 0.5」「命题 0.6」「§7」等。
- 交叉引用必须可点击，统一用 `\atgref{命题}{0.6}`、`\atgitemref{1.24}`、`\atgsecref{7}`（见 `tex/preamble.tex`）；每个编号定理类环境在 `\begin{...}` 后紧跟 `\label{item:NN}`。
- 习题编号用 `\ex{NN}`（自动生成 `\label{ex:NN}`），习题交叉引用统一用 `\atgexref{习题}{3.2}`。

## 工作流

后续每节只需新增 `src/zh/NN-slug.tex`，在 `main.tex` 中按序 `\input`，并在 `\atgchapter{...}{...}{...}` 的节列表里追加 `\atgsectionentry{序号}{标题}{标签}` 即可；目录会自动更新（latexmk 自动多轮编译）。
