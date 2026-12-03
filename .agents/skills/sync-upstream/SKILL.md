---
name: sync-upstream
description: 把原书（upstream remote，cosmicpython/book）的英文更新合并到 zh 翻译分支，找出漏译和“英文改了、中文没跟上”的段落并补译，需要时同步 fork 的 master。用户说“同步上游”“上游有更新”“拉一下更新”“检查漏译”时使用。
---

# 同步上游并补译

1. 确认在 `zh` 上、工作区干净，记下 `BASE=$(git rev-parse HEAD)`。
2. `git fetch upstream`（没有这个 remote 就先 `git remote add upstream https://github.com/cosmicpython/book.git`）。用 `git log --oneline zh..upstream/master` 和 `git diff zh...upstream/master` 看上游改了什么，简要告诉用户。
3. `git merge upstream/master`。冲突处理：上游的新英文和我们的中文都保留；上游删掉的英文行（注释、TODO 等）直接删，旁边的中文保留。
4. 检查译文：
   - `python3 .agents/skills/sync-upstream/scripts/find_untranslated.py --since $BASE` 找没有中文译文的英文段落。去掉 `--since` 是扫全书，基线是 0 处。
   - 脚本看不出“英文改了、中文没跟上”。对 `git diff $BASE -- '*.asciidoc'` 里改动的英文逐处对照中文；名单、列表类改动（比如致谢里加了人名）中文也要同步。
   - 代码块里的改动不用翻译，但要看看前后正文有没有提到被改掉的代码。
5. 按 `AGENTS.md` 的规则补译，术语用 `term-check` 的脚本确认。上游新增章节时，在 `Readme.md` 章节表加一行，译完标“（已翻译）”。
6. 再跑一次第 4 步，用 `deploy-site` 的构建步骤确认无报错，然后汇报。网站是否更新由用户决定。
7. 用户要求时同步 fork 的 master：`git push origin upstream/master:master`。只允许快进，被拒就报告，不要强推。
