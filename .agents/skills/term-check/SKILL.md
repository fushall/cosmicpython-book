---
name: term-check
description: 检查并统一全书的术语译法（如 Repository→仓储、Handler→处理器），维护术语表 glossary.tsv。用户说“术语检查”“统一译名”“这个词怎么翻”“加个术语”，或者翻译、校对前需要确认译法时使用。
---

# 术语检查与统一

术语表 `.agents/skills/term-check/glossary.tsv`：Tab 分隔两列，英文、中文首选译法。

## 检查

- 全书：`python3 .agents/skills/term-check/scripts/check_terms.py`，`[!!]` 表示有可疑位置。
- 单个术语：`--term <英文或中文>`；单个文件：`--file <name>.asciidoc`（可重复）。都会列出详情。
- 原理：英文段落和紧跟的中文译文配对，英文出现术语、中文里没有首选译法也没保留英文原词就报。括号里的英文注释不算保留原词，“仓库（repository）”照样会报。

## 判断与修改

报出来的是候选，逐处看上下文。以下情况不用改：
- repository 指 git / 代码仓库，或 warehouse（库存仓库），都译“仓库”。
- 术语是更长固定短语的一部分：three-layered architecture → 三层架构；core domain model → 核心领域模型。
- 拆开加注的写法，如“端口（Ports）和适配器（Adapters）”。

修改时：
- 只改中文译文，遵守 `AGENTS.md` 的双语排版规则。换词后整句要通顺，量词、搭配跟着调。
- 脚本每段只报一次。同一段里其他同类说法一起改，再 `grep` 一下旧译法，把同章里脚本没报的也改掉。
- 改完再跑一次，确认只剩上面这些例外。

## 批量修改

命中多、跨好几章时，可以并行派子代理（Sonnet 就够）：
- 按命中数分组，不必一章一个；只有例外或零命中的章不用派。
- 每个子代理只改分给它的文件，不做任何 git 操作，开始前先读 `AGENTS.md` 和本 skill。
- 收回后逐个检查：`git diff -U0 <file> | grep '^[-+][^-+]' | grep -v '[一-龥]'` 应该为空（只改了中文行）。最后全书再跑一次脚本。

## 增改术语

新术语先 `grep` 全书，默认用现有最多的译法，加一行到 glossary.tsv。只收书里实际出现的术语。
