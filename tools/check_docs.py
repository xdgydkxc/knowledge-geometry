#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文档自足性检查。

三条规则：
  R1  所有相对链接可解析（不出现断链）。
  R2  每个 〔对应 C#〕 标签在 README 的索引表中有登记，反之亦然。
  R3  跨文件链接不得成为"裸指针"：链接所在行/段落必须自带说明文字
      （去掉链接标记后至少 MIN_TEXT 个字符），否则读者被迫跳转才能读懂。

用法：  python3 tools/check_docs.py
退出码：0 = 通过；1 = 有违规。
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIN_TEXT = 25          # 去掉链接后至少保留的说明字符数
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+\.md(?:#[^)\s]*)?|[^)\s]+/)\)")
TAG = re.compile(r"〔对应 (C\d+)〕")


SKIP_DIRS = {".git", "tools", "node_modules"}


def iter_docs():
    """递归扫描所有文稿（一个思路一个文件夹）。"""
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS)
        for name in sorted(files):
            if name.endswith(".md"):
                yield os.path.join(base, name)


def is_local(target):
    return not re.match(r"^(https?:)?//", target) and not target.startswith("mailto:")


def check_links(docs):
    problems = []
    for path in docs:
        text = open(path, encoding="utf-8").read()
        here = os.path.dirname(path)
        for target in LINK.findall(text):
            if not is_local(target):
                continue
            target = target.split("#")[0]
            if not target:
                continue
            if not os.path.isfile(os.path.join(here, target)):
                problems.append((path, "R1 断链 -> %s" % target))
    return problems


def check_tags(docs):
    problems = []
    readme = os.path.join(ROOT, "README.md")
    index = set()
    if os.path.isfile(readme):
        rtext = open(readme, encoding="utf-8").read()
        index |= set(TAG.findall(rtext))
        index |= set(re.findall(r"^\|\s*(C\d+)\s*\|", rtext, re.M))   # 索引表首列

    used = {}
    for path in docs:
        if os.path.basename(path) == "README.md":
            continue
        for tag in TAG.findall(open(path, encoding="utf-8").read()):
            used.setdefault(tag, []).append(os.path.basename(path))

    for tag in sorted(used):
        if tag not in index:
            problems.append((readme, "R2 索引缺登记 -> %s（用于 %s）" % (tag, ", ".join(used[tag]))))
    for tag in sorted(index):
        if tag not in used:
            problems.append((readme, "R2 索引有登记但正文无使用 -> %s" % tag))
    return problems


NAV_HEADING = re.compile(r"^#{1,6}\s.*(目录|阅读顺序|索引|入口|参考文献)")
NAV_LINE = re.compile(r"^\s*[-*]\s*(读|先读|见|参见)\s")


def check_bare_pointers(docs):
    """R3：跨文件链接不得成为裸指针。

    豁免：README（本身就是索引）、导航性小节（目录/阅读顺序/索引）、
    以及"读 [01]"这类纯导航列表项。
    """
    problems = []
    for path in docs:
        if os.path.basename(path) == "README.md":
            continue
        in_nav = False
        for lineno, line in enumerate(open(path, encoding="utf-8"), 1):
            if line.startswith("#"):
                in_nav = bool(NAV_HEADING.match(line))
            if not LINK.search(line):
                continue
            if in_nav or NAV_LINE.match(line):
                continue
            if line.lstrip().startswith("|"):        # 表格行不算
                continue
            stripped = LINK.sub("", line)
            stripped = re.sub(r"[*_`#>\-\s]", "", stripped)
            if len(stripped) < MIN_TEXT:
                problems.append((path, "R3 裸指针（第 %d 行）：%s" % (lineno, line.strip()[:60])))
    return problems


def main():
    docs = list(iter_docs())
    checks = [("R1 链接可解析", check_links),
              ("R2 对应标签与索引一致", check_tags),
              ("R3 无裸指针", check_bare_pointers)]

    failed = 0
    print("扫描 %d 份文稿\n" % len(docs))
    for title, fn in checks:
        problems = fn(docs)
        if problems:
            failed += 1
            print("[FAIL] %s" % title)
            for path, msg in problems:
                print("       %s: %s" % (os.path.relpath(path, ROOT), msg))
        else:
            print("[ OK ] %s" % title)

    print()
    if failed:
        print("%d 项未通过。" % failed)
        return 1
    print("全部通过：文档之间不存在必须跳转才能读懂的依赖。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
