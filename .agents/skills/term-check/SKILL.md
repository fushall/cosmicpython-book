---
name: term-check
description: 检查并统一全书的术语译法（如 Repository→仓储、Handler→处理器），维护术语表 glossary.tsv。用户说“术语检查”“统一译名”“这个词怎么翻”“加个术语”，或者翻译、校对前需要确认译法时使用。
---

# 术语检查与统一

术语表：`.agents/skills/term-check/glossary.tsv`，Tab 分隔两列：英文、中文首选译法。

## 查询

- 全书汇总：`python3 .agents/skills/term-check/scripts/check_terms.py`。`[!!]` 表示有译文没用首选译法。
- 某个术语的可疑位置：`python3 .agents/skills/term-check/scripts/check_terms.py --term <英文或中文>`
- 脚本把每段英文和紧跟的中文译文配对。英文出现了术语，中文里既没有首选译法、也没保留英文原词，就报出来。代码块和行内代码会跳过。

## 判断与修改

报出来的只是候选，逐处读上下文再决定。以下情况不用改：
- 指 git / 代码仓库的 repository，用“仓库”。
- 术语只是更长短语的一部分，且有更贴切的固定译法：three-layered architecture → 三层架构；core domain model → 核心领域模型。
- 意译得更通顺、术语不是这句话的重点时（例如原文随口提到某个概念），可以保留，但涉及书中正式介绍的模式名时要用首选译法。

修改要求：
1. 只改中文译文，不碰英文原文、代码块、`((( )))` 索引条目和锚点，遵守 `AGENTS.md` 的双语排版规则。
2. 换词后整句要读得通，量词、搭配跟着调整，不要机械替换。
3. 改完再跑一次 `--term`，确认只剩合理的例外。
4. 提交前先让用户确认，message 用 `update <file>.asciidoc ...`。

## 增改术语

- 新术语：先 grep 全书看现有哪种译法最多，默认用最多的那个，加一行到 glossary.tsv。
- 改首选译法属于全书级改动，先问用户。
