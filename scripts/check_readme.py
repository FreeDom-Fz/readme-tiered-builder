#!/usr/bin/env python3
"""按档位校验 README.md 的版式。

用法：python check_readme.py <README.md> --tier base|advanced|deluxe
退出码：0 = 无 ERROR；1 = 有 ERROR。
"""
import argparse
import re
import sys

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\u2705\u274C\u2728\u2764\u2B50\u26A0\u2699\u2702\uFE0F]"
)
H1_MD = re.compile(r"^#\s+(\S.*)$")
H2 = re.compile(r"^##\s+(.*)$")
H3 = re.compile(r"^###\s+(.*)$")
HEAD_ID = re.compile(r"<a\s+id=\"([^\"]+)\"\s*></a>")
BACK = re.compile(r'<p align="right">\(<a href="#([\w-]+)">back to (top|contents)</a>\)</p>')
TOC_HREF = re.compile(r'<a href="#([\w-]+)">([^<]+)</a>')

PLACEHOLDERS = [
    "项目名", "章节标题", "章节标题二", "子节标题", "章节正文",
    "一句立场", "一句话说明这个仓库", "<用户名>", "<仓库名>",
    "anchor-id", "keyword-one", "English counterpart sentence", "Tech-Language",
]

issues = []


def add(level, line, msg):
    issues.append((level, line, msg))


def first_idx(lines):
    """首个正文行下标：跳过开头空行与开头整段 HTML 注释（骨架里的说明注释）。"""
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("<!--"):
            while i < n and "-->" not in lines[i]:
                i += 1
            i += 1
            continue
        return i
    return None


def section_title(raw):
    text = HEAD_ID.sub("", raw)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("*", "").strip()
    return text


def split_sections(lines):
    """返回 [{'line','id','title','body':[(lineno, text)]}]"""
    secs = []
    cur = None
    for i, line in enumerate(lines, 1):
        m = H2.match(line)
        if m:
            raw = m.group(1)
            mid = HEAD_ID.search(raw)
            cur = {"line": i, "id": mid.group(1) if mid else None,
                   "title": section_title(raw), "body": []}
            secs.append(cur)
        elif cur is not None:
            cur["body"].append((i, line))
    return secs


def clean_body(body):
    """去掉空行与紧随下一个章节的 HTML 注释（注释属于下一章的分组标记）。"""
    out = [t for _, t in body if t.strip()]
    while out and out[-1].strip().startswith("<!--"):
        out.pop()
    return out


def toc_block(lines):
    start = end = None
    for i, line in enumerate(lines, 1):
        if start is None and "<details>" in line:
            start = i
        elif start is not None and "</details>" in line:
            end = i
            break
    if start is None:
        return None, None, []
    block = lines[start - 1:end or len(lines)]
    hrefs = [(m.group(1), m.group(2).strip()) for line in block for m in [TOC_HREF.search(line)] if m]
    return start, end, hrefs


def check_common(lines, tier):
    text = "\n".join(lines)

    for i, line in enumerate(lines, 1):
        if EMOJI.search(line):
            add("ERROR", i, "出现 Emoji，三档共同禁止")
        s = line.strip()
        if s in ("---", "***", "___") or s.startswith("<hr"):
            add("ERROR", i, "手写分隔线，改用空行留白")
        if re.search(r"<(?!a\s+id)[^>]*\s(style|class)=\"", line):
            add("ERROR", i, "内联 style/class 会被 GitHub 剥离")
        for ph in PLACEHOLDERS:
            if ph in line:
                add("ERROR", i, f"模板占位残留：{ph}")

    heads = [l for l in lines if l.startswith("# ")]
    if tier != "deluxe":
        if len(heads) != 1:
            add("ERROR", 1, f"H1 数量为 {len(heads)}，应为 1")

    secs = split_sections(lines)
    if not secs:
        add("ERROR", 1, "没有 H2 章节")
    ids = [s["id"] for s in secs if s["id"]]
    all_ids = []
    for line in lines:
        m = re.match(r"^#{2,3}\s+", line)
        if m:
            mid = HEAD_ID.search(line)
            if mid:
                all_ids.append(mid.group(1))
    dup = {x for x in all_ids if all_ids.count(x) > 1}
    for d in sorted(dup):
        add("ERROR", 1, f"章节 id 重复：{d}")

    for s in secs:
        body = clean_body(s["body"])
        content = [t for t in body if not BACK.search(t)]
        if not content:
            add("ERROR", s["line"], f"章节「{s['title']}」没有正文")

    for s in secs:
        name = s["title"]
        if not name:
            continue
        if re.search(r"\b(vs\.?|and|with|for|the|my)\b", name, re.I):
            add("WARN", s["line"], f"章节名「{name}」像口语整句，确认是否书面名词性")
        if "?" in name or "？" in name:
            add("WARN", s["line"], f"章节名「{name}」是问句")
        if re.search(r"[你我]", name):
            add("WARN", s["line"], f"章节名「{name}」含第一人称")
        if re.search(r"[\u4e00-\u9fff]", name):
            if re.search(r"[（(][^)）]*[)）]", name):
                add("ERROR", s["line"], f"章节名「{name}」带括号补语")
            cn = len(re.findall(r"[\u4e00-\u9fff]", name))
            if not 2 <= cn <= 8:
                add("WARN", s["line"], f"章节名「{name}」汉字数 {cn}，应在 2–8")

    for i, line in enumerate(lines, 1):
        if re.match(r"^#{2,4}\s*.*(License|许可证|授权协议|致谢|Acknowledg|联系方式|Contact|友情链接|版权)",
                    line, re.I):
            add("WARN", i, "许可 / 隐私 / 致谢类章节：确认是原文已有的实质内容，不是新编出来的")

    # 章节之间留白：基础版一个空行，高级/尊享版两个空行
    need = 1 if tier == "base" else 2
    for s in secs[1:]:
        j = s["line"] - 2
        blanks = 0
        while j >= 0:
            line = lines[j].strip()
            if not line:
                blanks += 1
            elif line.startswith("<!--"):
                if blanks:
                    break
            else:
                break
            j -= 1
        if blanks < need:
            add("WARN", s["line"], f"章节之间留白不足 {need} 个空行")
    return secs, all_ids


def check_base(lines, text):
    bans = {
        "<a id=": "基础版不出现锚点",
        "<details": "基础版不出现折叠目录",
        "<div": "基础版不出现居中容器",
        "shields.io": "基础版不出现徽章",
        '<p align="right">': "基础版不出现回链",
        "back to": "基础版不出现回链",
    }
    for key, msg in bans.items():
        for i, line in enumerate(lines, 1):
            if key in line:
                add("ERROR", i, msg)
                break
    first = first_idx(lines)
    if first is not None and not H1_MD.match(lines[first].strip()):
        add("ERROR", first + 1, "首行应为 `# 项目名`")
    head_zone = [l.strip() for l in lines[first:first + 6]] if first is not None else []
    if not any(re.match(r"^\*\*.+\*\*$", l) for l in head_zone):
        add("ERROR", (first or 0) + 3, "H1 下方缺加粗概括句 `**…**`")
    for s in split_sections(lines):
        if s["id"]:
            add("ERROR", s["line"], "基础版章节标题不带 id")


def check_advanced(lines, text, ids):
    for key, msg in {"<div align": "高级版不出现居中容器",
                     "shields.io": "高级版不出现徽章",
                     "readme-top": "高级版回链指向 #table-of-contents，不用 readme-top"}.items():
        for i, line in enumerate(lines, 1):
            if key in line:
                add("ERROR", i, msg)
                break
    if '<a id="table-of-contents"></a>' not in text:
        add("ERROR", 1, "缺目录锚点 <a id=\"table-of-contents\"></a>")
    start, end, hrefs = toc_block(lines)
    if start is None:
        add("ERROR", 1, "缺 <details> 折叠目录")
    else:
        anchor_line = next((i for i, l in enumerate(lines, 1)
                            if '<a id="table-of-contents"></a>' in l), None)
        if anchor_line and anchor_line > start:
            add("ERROR", anchor_line, "目录锚点应在 <details> 之前")
        if not any("<ol>" in l for l in lines[start:end or len(lines)]):
            add("ERROR", start, "目录未用 <ol> 有序列表")
    first = first_idx(lines)
    head_zone = [l.strip() for l in lines[first:first + 6]] if first is not None else []
    if not any(re.match(r"^\*\*.+\*\*$", l) for l in head_zone):
        add("ERROR", (first or 0) + 3, "H1 下方缺加粗概括句 `**…**`")
    secs = split_sections(lines)
    for s in secs:
        if not s["id"]:
            add("ERROR", s["line"], f"章节「{s['title']}」缺显式 id")
        body = clean_body(s["body"])
        if not body or not BACK.search(body[-1]):
            add("ERROR", s["line"], f"章节「{s['title']}」末尾缺 back to contents 回链")
        elif BACK.search(body[-1]).group(1) != "table-of-contents":
            add("ERROR", s["line"], "回链目标应为 #table-of-contents")
    _check_toc(hrefs, ids)


def check_deluxe(lines, text, ids):
    first = lines[first_idx(lines)].strip() if first_idx(lines) is not None else ""
    if first != '<a id="readme-top"></a>':
        add("ERROR", 1, "首行应为 <a id=\"readme-top\"></a>")
    if '<div align="center">' not in text:
        add("ERROR", 1, "缺居中容器 <div align=\"center\">")
    if text.count("<h1") != 1 or '<h1 align="center">' not in text:
        add("ERROR", 1, "H1 应为唯一一个 <h1 align=\"center\">")
    if text.count("> *「") != 1:
        add("ERROR", 1, "金句应为一条 `> *「…」*`")
    imgs = [l for l in lines if "img.shields.io" in l]
    if len(imgs) < 2 or len(imgs) > 4:
        add("ERROR", 1, f"徽章 {len(imgs)} 个，应为 2–4 个")
    for l in imgs:
        if "style=flat-square" not in l:
            add("ERROR", 1, "徽章缺 ?style=flat-square")
    if "<strong>" not in text:
        add("ERROR", 1, "头部缺 <strong> 概括句")
    if '<a id="table-of-contents"></a>' in text:
        add("ERROR", 1, "尊享版不加 table-of-contents 锚点，回链回 readme-top")
    secs = split_sections(lines)
    for s in secs:
        if not s["id"]:
            add("ERROR", s["line"], f"章节「{s['title']}」缺显式 id")
        body = clean_body(s["body"])
        if not body or not BACK.search(body[-1]):
            add("ERROR", s["line"], f"章节「{s['title']}」末尾缺 back to top 回链")
        elif BACK.search(body[-1]).group(1) != "readme-top":
            add("ERROR", s["line"], "回链目标应为 #readme-top")
    start, end, hrefs = toc_block(lines)
    if start is None:
        add("ERROR", 1, "缺 <details> 折叠目录")
    else:
        if not any("<ol>" in l for l in lines[start:end or len(lines)]):
            add("ERROR", start, "目录未用 <ol> 有序列表")
    _check_toc(hrefs, ids)
    div_end = text.find("</div>")
    head = text[:div_end] if div_end > 0 else ""
    nav = [m.group(1) for m in TOC_HREF.finditer(head)]
    nav = [h for h in nav if h in ids]
    if nav and not 3 <= len(nav) <= 5:
        add("ERROR", 1, f"导航行 {len(nav)} 条，应为 3–5 条或整组省略")
    for h in [m.group(1) for m in TOC_HREF.finditer(head)]:
        if h not in ids:
            add("ERROR", 1, f"导航锚点 #{h} 指向不存在的章节")


def _check_toc(hrefs, ids):
    for href, _ in hrefs:
        if href not in ids:
            add("ERROR", 1, f"目录锚点 #{href} 指向不存在的章节")
    order = [h for h, _ in hrefs if h in ids]
    if order != [i for i in ids if i in order]:
        add("WARN", 1, "目录顺序与正文章节顺序不一致")


def strip_comments(lines):
    """把 HTML 注释内容抹成空串（渲染不可见），行号不变。"""
    out, in_c = [], False
    for line in lines:
        s = line
        if in_c:
            if "-->" in s:
                s = s.split("-->", 1)[1]
                in_c = False
            else:
                s = ""
        if "<!--" in s:
            head, _, tail = s.partition("<!--")
            if "-->" in tail:
                s = head + tail.split("-->", 1)[1]
            else:
                s, in_c = head, True
        out.append(s)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("readme")
    ap.add_argument("--tier", required=True, choices=["base", "advanced", "deluxe"])
    a = ap.parse_args()
    with open(a.readme, encoding="utf-8") as f:
        text = f.read()
    lines = strip_comments(text.splitlines())
    text = "\n".join(lines)

    secs, ids = check_common(lines, a.tier)
    if a.tier == "base":
        check_base(lines, text)
    elif a.tier == "advanced":
        check_advanced(lines, text, ids)
    else:
        check_deluxe(lines, text, ids)

    errs = [i for i in issues if i[0] == "ERROR"]
    warns = [i for i in issues if i[0] == "WARN"]
    print(f"{a.readme}  [tier={a.tier}]")
    for level, line, msg in sorted(issues, key=lambda x: (x[0] != "ERROR", x[1])):
        print(f"{level:<5} L{line:<4} {msg}")
    verdict = "通过" if not errs else "不通过"
    print(f"\n结果：{len(errs)} ERROR / {len(warns)} WARN → {verdict}")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
