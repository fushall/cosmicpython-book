---
name: sync-upstream
description: 把上游英文原书（origin/master）的更新合并到 zh 翻译分支，找出缺少中文译文的段落并按双语排版规则补译。用户说“同步上游”“合并 master”“检查漏译”“找没翻译的段落”时使用。
---

# 同步上游并补译

翻译规则以仓库根目录的 `AGENTS.md` 为准，术语以 `.agents/skills/term-check/glossary.tsv` 为准。

## 步骤

1. 确认在 `zh` 分支、工作区干净：`git status`。记下当前 HEAD：`BASE=$(git rev-parse HEAD)`。
2. 拉取并合并上游：`git fetch upstream && git merge upstream/master`。
   - `upstream` 是原书仓库 `https://github.com/cosmicpython/book.git`，没有这个 remote 时先 `git remote add upstream <url>`。不要用 `origin/master`，那是 fork 里的副本，可能落后于原书。
   - 合并前先 `git log --oneline zh..upstream/master` 和 `git diff zh...upstream/master --stat` 看看上游改了什么，把概况报告给用户。
   - 冲突多半是同一段英文上游改了、我们在它后面加了中文。处理办法：保留上游的新英文，保留我们的中文段落；如果英文意思变了，标记出来等第 4 步重译。
3. 找漏译：`python3 .agents/skills/sync-upstream/scripts/find_untranslated.py --since $BASE`
   - 不加 `--since` 就扫描全书。全书扫描已知会报 6 处，基本都可以保留：`book.asciidoc` 书名、`preface.asciidoc` 末尾的 O'Reilly 联系方式。`chapter_12_cqrs.asciidoc` 里 `redis_readmodel_client` 的块标题是真的漏译了。
   - 脚本找不到“英文改了但中文没跟着改”的情况。对 `git diff $BASE -- '*.asciidoc'` 里改动的英文段落，逐个对照后面的中文看是否还对得上。例如上游在 `preface.asciidoc` 的致谢名单里加了人名，中文名单也要同步加上。
   - 代码块（`----` 之间）里的改动不用翻译，但要看看前后中文正文有没有提到被改掉的代码。
4. 按 `AGENTS.md` 的排版规则补译或重译。补译前用 `python3 .agents/skills/term-check/scripts/check_terms.py --term <术语>` 确认术语译法。
5. 如果上游新增了章节文件，在 `Readme.md` 的章节表里加一行，翻译完成后标“（已翻译）”。
6. 再跑一次第 3 步，确认没有新的漏译，然后把结果汇报给用户。合并提交和译文提交都等用户确认后再做，译文提交的 message 用 `update <file>.asciidoc ...`。
