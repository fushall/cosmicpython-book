# AGENTS.md

本仓库是 *Architecture Patterns with Python*（cosmicpython）的中英双语翻译版，翻译在 `zh` 分支进行。

## 双语排版规则（编辑 `*.asciidoc` 时必须遵守）

- 保留英文原段落不动，中文译文作为独立段落紧跟其后，中间空一行。不要删除或改写英文原文。
- 标题：`== English Title` 的下一行直接写中文标题（普通文本行，不加 `=`）。
- 块标题（代码清单、图片、表格）：`.English caption（中文译文）`，使用全角括号。
- 行内提示（`NOTE:` / `TIP:` 等）和列表项：中文接在英文的下一行，不空行。
- 不翻译、不改动：`[source,...]` 代码块内容（包括代码注释）、`((( )))` 索引条目、`[[anchor]]`、`<<xref>>` 目标、`[role=...]` 等属性行、链接 URL。

## 术语

术语译法以 `.agents/skills/term-check/glossary.tsv` 为准；表里没有的词，先 `grep` 现有 `*.asciidoc` 沿用已有译法。改首选译法是全书级改动，先问用户。

## Git

- `upstream` 是原书 `cosmicpython/book`，英文更新从这里拉；`origin` 是 fork `fushall/cosmicpython-book`，推送到这里。fork 的 `master` 只做原书镜像，不提交改动。
- 本机有多个 GitHub 账号。本仓库的 `.git/config` 已单独配好提交身份（fushall 的 noreply 邮箱）和推送用的 SSH key（`core.sshCommand`）。不要改全局 git 配置或 `~/.ssh/config`，不要用 `gh auth setup-git`；推送鉴权失败就停下来问用户。
- `gh` 未登录（推送只靠 SSH）。查 GitHub 上的 PR / issue 用公开 API（`curl https://api.github.com/repos/...`）。
- 用户习惯一批改动合成一个提交，不必按文件拆分；推送前先问。
- 发现原书本身的问题（构建报错、笔误等）：先查上游有没有现成的 PR / issue。有就在 `zh` 上做一模一样的改动，以后合并不冲突；不要改英文原文的措辞。

## 构建与部署

- 网站构建、预览、部署见 `deploy-site` skill。改了表格、块、标题等结构后，构建一次确认无报错。
- `make html` / `make test` 是原书的流程（`make test` 依赖 `code` 子模块各章节分支），与翻译无关，不要跑。

## 维护这些说明

- 本文件只放每次都要遵守的规则；只在某个流程里用到的经验写进对应 skill（`.agents/skills/`，`.claude/skills` 是指向它的软链接）。
- 同一条经验只写一处。做任务时发现说明过时、错误或多余，顺手改掉或删掉。
- 不记会变的东西（统计数字、行号、一次性结果）；能用脚本检查的就改脚本，不写成说明。
