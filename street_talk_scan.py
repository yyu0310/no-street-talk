#!/usr/bin/env python3
"""no-street-talk scanner: find colloquial Chinese in formal writing using street_talk.tsv.

Usage:
  python3 street_talk_scan.py <file> [...]   exit 1 if anything matches, 0 if clean
  python3 street_talk_scan.py --selftest

Marp decks (front matter contains marp: true) skip the front matter and HTML comments,
because speaker notes are not shown to the audience.
Plain regex per line, so it cannot judge tone. The skill's sentence-by-sentence
read covers that, and new phrases it finds go back into the TSV.
"""
import re
import sys
from pathlib import Path

TSV = Path(__file__).with_name("street_talk.tsv")


def load(tsv=TSV):
    rules = []
    for ln in tsv.read_text(encoding="utf-8").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        pat, sug, *src = ln.split("\t")
        rules.append((re.compile(pat), sug, src[0] if src else ""))
    return rules


def visible_lines(text):
    """Return (line number, text). Marp decks drop front matter, style and HTML comments; line numbers stay as in the file."""
    lines = text.split("\n")
    marp = text.lstrip().startswith("---") and "marp: true" in text[:400]
    if not marp:
        return list(enumerate(lines, 1))
    out, in_fm, in_cmt = [], False, False
    for i, ln in enumerate(lines, 1):
        if i == 1 and ln.strip() == "---":
            in_fm = True
            continue
        if in_fm:
            if ln.strip() == "---":
                in_fm = False
            continue
        ln = re.sub(r"<!--.*?-->", "", ln)
        ln = re.sub(r"<style[^>]*>.*?</style>", "", ln)
        if in_cmt:
            if "-->" in ln:
                in_cmt, ln = False, ln.split("-->", 1)[1]
            else:
                continue
        if "<!--" in ln:
            in_cmt, ln = True, ln.split("<!--", 1)[0]
        out.append((i, ln))
    return out


def scan(text, rules):
    hits = []
    for i, ln in visible_lines(text):
        for rx, sug, src in rules:
            m = rx.search(ln)
            if m:
                hits.append((i, m.group(0), sug, ln.strip()))
    return hits


def selftest():
    rules = load()
    deck = "---\nmarp: true\nstyle: |\n  a { b: c; }\n---\n\n# 標題\n\n修法後不用查\n\n<!--\n講稿裡不用查也沒關係\n-->\n\n團隊變閒了\n"
    h = scan(deck, rules)
    assert [x[0] for x in h] == [9, 15], h            # speaker notes and front matter are skipped
    assert scan("團隊手上少了一批工作", rules)
    assert scan("仍要查核", rules) == [] and scan("要查核", rules) == []
    assert scan("修法後要查", rules)                   # 要查 only on its own
    assert scan("冷氣抓 1.5 倍", rules)
    assert scan("這樣就好啦", rules) and scan("好啦，", rules)
    assert scan("本案須經查核", rules) == []
    # formal phrases that contain a listed word must stay clean
    for s in ["其實施細則由主管機關定之", "在一定程度上", "投資人需要查詢公開資訊", "以下法條適用", "升息已是大概率事件"]:
        assert scan(s, rules) == [], s
    print("selftest ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    if args[0] == "--selftest":
        selftest()
        sys.exit(0)
    rules, total = load(), 0
    for f in args:
        for i, word, sug, ln in scan(Path(f).read_text(encoding="utf-8"), rules):
            total += 1
            print(f"{f}:{i}\t「{word}」→ {sug}\t| {ln[:80]}")
    print(f"street_talk_scan: {total} 處")
    sys.exit(1 if total else 0)
