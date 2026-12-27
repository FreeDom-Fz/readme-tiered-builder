#!/usr/bin/env python3
"""判仓库体积，给 README 档位建议。

用法：python survey_repo.py <仓库路径>
退出码：0 = 小（基础版）；2 = 大（需询问用户选高级版/尊享版）；1 = 路径无效。
"""
import os
import sys
from collections import Counter

SKIP_DIRS = {
    ".git", "node_modules", "dist", "build", ".next", ".nuxt", ".venv", "venv",
    "vendor", "__pycache__", "target", ".idea", ".vscode", ".dart_tool",
    ".gradle", "Pods", "coverage", ".pytest_cache", ".docusaurus", ".turbo",
}
SKIP_EXT = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".bmp", ".psd",
    ".ttf", ".otf", ".woff", ".woff2", ".eot", ".mp4", ".mov", ".webm", ".mp3",
    ".wav", ".zip", ".rar", ".7z", ".gz", ".tar", ".jar", ".apk", ".exe", ".dll",
    ".so", ".dylib", ".lock", ".pdf", ".xlsx", ".docx", ".pptx", ".db", ".sqlite",
}
LANG_BY_EXT = {
    ".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript",
    ".jsx": "JavaScript", ".dart": "Dart", ".go": "Go", ".rs": "Rust", ".java": "Java",
    ".kt": "Kotlin", ".swift": "Swift", ".c": "C", ".cpp": "C++", ".cs": "C#",
    ".rb": "Ruby", ".php": "PHP", ".html": "HTML", ".css": "CSS", ".sh": "Shell",
    ".md": "Markdown", ".vue": "Vue", ".m": "Objective-C",
}
DOC_EXT = {".md", ".mdx", ".txt", ".rst"}


def survey(root: str):
    files, size = [], 0
    top_dirs, docs, langs = set(), 0, Counter()
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith(".")]
        depth = os.path.relpath(dirpath, root).count(os.sep)
        if depth == 0:
            depth = 0
        else:
            depth = depth + 1
        for name in filenames:
            ext = os.path.splitext(name)[1].lower()
            if ext in SKIP_EXT:
                continue
            path = os.path.join(dirpath, name)
            try:
                size += os.path.getsize(path)
            except OSError:
                pass
            files.append(os.path.relpath(path, root))
            rel = os.path.relpath(path, root)
            parts = rel.split(os.sep)
            if len(parts) > 1:
                top_dirs.add(parts[0])
            if ext in DOC_EXT and name.lower() != "readme.md":
                docs += 1
            if ext in LANG_BY_EXT:
                langs[LANG_BY_EXT[ext]] += 1
    return {
        "size_kb": round(size / 1024, 1),
        "files": len(files),
        "top_dirs": len(top_dirs),
        "top_dir_names": sorted(top_dirs)[:12],
        "docs": docs,
        "lang": langs.most_common(3),
        "file_list": files,
    }


def main():
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    if not os.path.isdir(root):
        print(f"路径无效：{root}")
        return 1
    d = survey(root)
    small = d["files"] <= 20 and d["top_dirs"] <= 4 and d["docs"] <= 2
    tier = "base" if small else "ask"
    print(f"仓库路径：{os.path.abspath(root)}")
    print(f"体积：{d['size_kb']} KB ｜ 有效文件 {d['files']} ｜ 一级目录 {d['top_dirs']} ｜ 文档 {d['docs']}")
    if d["top_dir_names"]:
        print("一级目录：" + "、".join(d["top_dir_names"]))
    if d["lang"]:
        print("占比最高扩展名：" + "、".join(f"{k}×{v}" for k, v in d["lang"]))
    print()
    if small:
        print("判定：小 → 基础版（直接生成，不询问）")
        return 0
    reasons = []
    if d["files"] > 20:
        reasons.append(f"有效文件 {d['files']} > 20")
    if d["top_dirs"] > 4:
        reasons.append(f"一级目录 {d['top_dirs']} > 4")
    if d["docs"] > 2:
        reasons.append(f"文档 {d['docs']} > 2")
    print("判定：大 → 询问用户选 高级版 / 尊享版（依据：" + "；".join(reasons) + "）")
    return 2


if __name__ == "__main__":
    sys.exit(main())
