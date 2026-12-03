#!/usr/bin/env python3
"""按 glossary.tsv（英文、中文两列）检查译文是否用了首选译法。

做法：把每段英文和紧跟其后的中文译文配成一对（标题、块标题、列表项等
英中写在同一段里的，就把这一段当成一对）。英文里出现了术语，而对应中文里
既没有首选译法、也没有保留英文原词（括号里的英文注释不算），就报告出来。结果是候选，要看上下文判断。

用法：
  check_terms.py                 # 汇总：每个术语出现几对、其中几对没用首选译法
  check_terms.py --details       # 另外列出每处可疑位置
  check_terms.py --term 仓储     # 只看某个术语（英文或中文都行），自动带 --details
  check_terms.py --file chapter_02_repository.asciidoc   # 只查某个文件，自动带 --details
"""
import argparse
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
CJK = re.compile(r"[一-鿿]")
VERBATIM = re.compile(r"^(-{4,}|\.{4,}|\+{4,}|/{4,})\s*$")
BOUNDARY = re.compile(r"^(={4,}|\*{4,}|_{4,}|\|===|--)\s*$")
META_LINE = re.compile(
    r"^(\[\[.*\]\]|\[.*\]|\(\(\(.*\)\)\)|image::.*|include::.*|:[\w!-]+:.*|"
    r"ifdef::.*|ifndef::.*|endif::.*|//.*)\s*$"
)
GLOSS = re.compile(r"（[^（）]*）|\([^()]*\)")
STRIP = [re.compile(p) for p in (r"\(\(\(.*?\)\)\)", r"<<[^>]*>>", r"`[^`]*`", r"https?://\S+")]


def load_glossary():
    with open(HERE.parent / "glossary.tsv", encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))[1:]
    return [{"en": r[0], "zh": r[1], "re": term_regex(r[0])} for r in rows if len(r) >= 2]


def term_regex(en):
    words = re.split(r"[\s-]+", en)
    last = words[-1]
    last = last[:-1] + "(?:y|ies)" if last.endswith("y") else re.escape(last) + "(?:s|es)?"
    body = r"[\s-]*".join([re.escape(w) for w in words[:-1]] + [last])
    # 不用 \b：asciidoc 斜体 _term_ 的下划线算单词字符，会漏掉斜体术语
    return re.compile(rf"(?<![A-Za-z]){body}(?![A-Za-z])", re.I)


def clean(lines):
    text = "\n".join(l for l in lines if not META_LINE.match(l.strip()))
    for pat in STRIP:
        text = pat.sub(" ", text)
    return text


def blocks(lines):
    fence, cur, start = None, [], 0
    for i, line in enumerate(lines, 1):
        if fence:
            if line.strip() == fence:
                fence = None
            continue
        if VERBATIM.match(line) or not line.strip() or BOUNDARY.match(line):
            if cur:
                yield start, clean(cur)
            cur = []
            if VERBATIM.match(line):
                fence = line.strip()
            continue
        if not cur:
            start = i
        cur.append(line)
    if cur:
        yield start, clean(cur)


def pairs(path):
    """yield (行号, 英文部分, 中文部分)。"""
    items = [(n, t) for n, t in blocks(path.read_text(encoding="utf-8").splitlines()) if t.strip()]
    i = 0
    while i < len(items):
        n, text = items[i]
        if CJK.search(text):
            en = "\n".join(l for l in text.splitlines() if not CJK.search(l))
            yield n, en, text
            i += 1
        elif i + 1 < len(items) and CJK.search(items[i + 1][1]):
            yield n, text, items[i + 1][1]
            i += 2
        else:
            i += 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--details", action="store_true")
    ap.add_argument("--term")
    ap.add_argument("--file", action="append", help="只检查指定的 .asciidoc 文件（可重复），自动带 --details")
    args = ap.parse_args()
    terms = load_glossary()
    if args.term:
        terms = [t for t in terms if args.term.lower() in (t["en"].lower(), t["zh"])]
        args.details = True
    files = sorted(ROOT.glob("*.asciidoc"))
    if args.file:
        names = {Path(x).name for x in args.file}
        files = [f for f in files if f.name in names]
        args.details = True
    all_pairs = [(f.name, n, en, zh) for f in files for n, en, zh in pairs(f)]
    for t in terms:
        hits = [p for p in all_pairs if t["re"].search(p[2])]
        # 中文里保留英文原词（如 CQRS）算对；但括号里的英文注释不算，“仓库（repository）”仍要报
        bad = [p for p in hits if t["zh"] not in p[3] and not t["re"].search(GLOSS.sub("", p[3]))]
        flag = "!!" if bad else "ok"
        print(f"[{flag}] {t['en']} → {t['zh']}：出现 {len(hits)} 处，未用首选译法 {len(bad)} 处")
        if args.details:
            for f, n, en, zh in bad:
                m = t["re"].search(en)
                ctx = en[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")
                print(f"     {f}:{n}: …{ctx}…")
                print(f"         译文：{zh.strip().replace(chr(10), ' ')[:110]}")


if __name__ == "__main__":
    main()
