# AGENTS.md

本仓库是 *Architecture Patterns with Python*（cosmicpython）的中英双语翻译版。翻译在 `zh` 分支进行；`master` 跟踪上游英文原书。

## 双语排版规则（编辑 `*.asciidoc` 时必须遵守）

- 保留英文原段落不动，中文译文作为独立段落紧跟其后，中间空一行。不要删除或改写英文原文。
- 标题：`== English Title` 的下一行直接写中文标题（普通文本行，不加 `=`）。
- 块标题（代码清单、图片、表格）：`.English caption（中文译文）`，使用全角括号。
- 行内提示（`NOTE:` / `TIP:` 等）：中文接在英文段落末尾的下一行，不空行。
- 不翻译、不改动：`[source,...]` 代码块内容（包括代码注释）、`((( )))` 索引条目、`[[anchor]]`、`<<xref>>` 目标、`[role=...]` 等属性行、链接 URL。
- 中文里引用代码标识符照原样保留反引号，例如 `` `Repository` ``。

## 术语

- 术语译法以 `.agents/skills/term-check/glossary.tsv` 为准（例如 Repository → 仓储，但指 git 代码仓库时用“仓库”）。术语表里没有的词，先 `grep` 现有 `*.asciidoc` 沿用已有译法。
- 统一译名、维护术语表用 `term-check` skill；同步上游、找漏译用 `sync-upstream` skill。

## 工作流

- 同步上游英文：从 `upstream` remote（原书仓库 `cosmicpython/book`）合并 `upstream/master` 到 `zh`，不要用 fork 里可能落后的 `origin/master`。完整流程见 `sync-upstream` skill。
- Commit message 风格：`update <file>.asciidoc [<file2>.asciidoc ...]`。
- `Readme.md` 的章节表用“（已翻译）”标记翻译状态。
- 构建检查用 `make html`（需要 asciidoctor，本机默认未安装）。`make test` / `tests.py` 依赖 `code` git 子模块的各章节分支，与翻译工作无关，不要跑。
