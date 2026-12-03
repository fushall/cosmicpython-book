#!/usr/bin/env python3
"""找出 asciidoc 里缺少中文译文的英文段落。

规则（对应 AGENTS.md 的双语排版约定）：一个英文段落要么自己包含中文
（标题、块标题、行内提示、列表项、表格单元格都是这种写法），要么紧跟着的
下一个段落包含中文。两者都不满足就报告为疑似漏译。

用法：
  find_untranslated.py                  # 扫描仓库根目录下所有 *.asciidoc
  find_untranslated.py FILE...          # 只扫描指定文件
  find_untranslated.py --since REV      # 只报告 REV 之后改动过的行附近的段落
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CJK = re.compile(r"[一-鿿]")
WORD = re.compile(r"[A-Za-z]{2,}")
VERBATIM = re.compile(r"^(-{4,}|\.{4,}|\+{4,}|/{4,})\s*$")
BOUNDARY = re.compile(r"^(={4,}|\*{4,}|_{4,}|\|===|--)\s*$")
META_LINE = re.compile(
    r"^(\[\[.*\]\]|\[.*\]|\(\(\(.*\)\)\)|image::.*|include::.*|:[\w!-]+:.*|"
    r"ifdef::.*|ifndef::.*|endif::.*|//.*)\s*$"
)
STRIP = [
    re.compile(r"\(\(\(.*?\)\)\)"),        # 索引条目
    re.compile(r"<<[^>]*>>"),              # 交叉引用
    re.compile(r"`[^`]*`"),                # 行内代码
    re.compile(r"https?://\S+"),           # URL
    re.compile(r"^<\d+>", re.M),          # 代码 callout 编号
]


def blocks(lines):
    """按空行和分隔符切段，跳过代码等原样块。yield (起始行号, 段落行列表)。"""
    verbatim = None
    cur, start = [], 0
    for i, raw in enumerate(lines, 1):
        line = raw.rstrip("\n")
        if verbatim:
            if line.strip() == verbatim:
                verbatim = None
            continue
        m = VERBATIM.match(line)
        if m:
            if cur:
                yield start, cur
            cur = []
            verbatim = line.strip()
            continue
        if not line.strip() or BOUNDARY.match(line):
            if cur:
                yield start, cur
            cur = []
            continue
        if not cur:
            start = i
        cur.append(line)
    if cur:
        yield start, cur


def prose(block_lines):
    text = "\n".join(l for l in block_lines if not META_LINE.match(l.strip()))
    for pat in STRIP:
        text = pat.sub(" ", text)
    return text


def scan(path, only_lines=None):
    lines = path.read_text(encoding="utf-8").splitlines()
    items = []
    for start, bl in blocks(lines):
        text = prose(bl)
        if not text.strip():
            continue  # 纯元数据段（锚点、索引、图片……）
        if bl[0][:1] in (" ", "\t"):
            continue  # 缩进的字面量段落（代码片段）
        items.append((start, start + len(bl) - 1, bl, text))
    hits = []
    for idx, (start, end, bl, text) in enumerate(items):
        if CJK.search(text) or len(WORD.findall(text)) < 4:
            continue
        nxt = items[idx + 1][3] if idx + 1 < len(items) else ""
        if CJK.search(nxt):
            continue
        if only_lines is not None and not any(start <= n <= end for n in only_lines):
            continue
        hits.append((start, bl[0].strip()[:90]))
    return hits


def changed_lines(rev, path):
    out = subprocess.run(
        ["git", "diff", "-U0", rev, "--", str(path)],
        cwd=ROOT, capture_output=True, text=True, check=True,
    ).stdout
    nums = set()
    for m in re.finditer(r"^@@ .* \+(\d+)(?:,(\d+))? @@", out, re.M):
        a, n = int(m.group(1)), int(m.group(2) or 1)
        nums.update(range(a, a + max(n, 1)))
    return nums


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--since", help="只看相对该 git revision 改动过的段落")
    args = ap.parse_args()
    # book.asciidoc 只是 include 全书的入口，书名保持英文
    files = [Path(f) for f in args.files] or sorted(f for f in ROOT.glob("*.asciidoc") if f.name != "book.asciidoc")
    total = 0
    for f in files:
        f = f if f.is_absolute() else ROOT / f
        only = changed_lines(args.since, f) if args.since else None
        if only is not None and not only:
            continue
        for line_no, snippet in scan(f, only):
            print(f"{f.relative_to(ROOT)}:{line_no}: {snippet}")
            total += 1
    print(f"\n共 {total} 处疑似漏译", file=sys.stderr)


if __name__ == "__main__":
    main()
