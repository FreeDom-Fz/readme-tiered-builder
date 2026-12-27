---
name: readme-tiered-builder
description: 读仓库判体积选档，按仓库内容自己写 README、套对应档位版式、校验后推到 GitHub。小仓库直接基础版；体积大先问用户要高级版还是尊享版。Use when 用户说「写 README、重写 README、README 排版、整理仓库自述、README 上架 GitHub」。
metadata:
  version: "2.4.0"
  language: zh
---

# README 分档生成与上架

判档 → 读材料 → 写内容 → 套版式 → 校验 → 上架，六步走完再交付。

## 硬约束

| # | 约束 |
|---|---|
| H1 | 判小走基础版、不问；判大由用户选档，不回话不写正文 |
| H2 | 每句能回指仓库文件；指不回去的删掉，不用常识补功能、平台、版本号 |
| H3 | 档位元素不混用，只用当前档位那一份骨架 |
| H4 | 校验 0 ERROR 且用户看过 diff 才 push |
| H5 | 上架只改 `README.md`，禁用 `git add -A` / `-a` |

用户点名档位或点名要某元素时以用户为准，偏离写进交付说明。

## 1 判档

```bash
python <SKILL.md 所在目录>/scripts/survey_repo.py <仓库路径>
```

`0` = 小，走基础版；`2` = 大，停下问用户：「高级版＝纯 markdown 头部＋折叠目录＋章节回链；尊享版＝再加居中头部七项（金句、徽章、概括句、译文、关键词、导航）」。阈值与人工数法见 `references/rules.md`。

## 2 读材料

现有 README → 其余 `.md`（docs、CHANGELOG、CONTRIBUTING）→ 依赖与入口（`package.json`、`pubspec.yaml`、`SKILL.md`、`main.*`）→ 两层目录树 → LICENSE 类型、近 20 条 `git log`、tag。边读边记信息块：块名｜摘要｜出处路径。

## 3 写内容

根据仓库内容自行分章、排顺序、取名字、写正文。篇幅随档位：基础版一屏读完，大档不注水。只守 H2。

## 4 套版式

复制 `templates/<档位>.md`，占位全替换、一个不留，示例章节按第 3 步的章留、删、增。版式细节查 `references/rules.md`；成品长相看 `references/examples/<档位>.md`，此时才打开，只学头部与留白，不抄它的章节。

## 5 校验

```bash
python <SKILL.md 所在目录>/scripts/check_readme.py <README.md> --tier base|advanced|deluxe
```

ERROR 改到 0；WARN 逐条判断，留下的写一行理由。人工只核事实：金句是立场、徽章有出处、结构树与真实目录一致。

## 6 上架 GitHub

1. 完整克隆（不加 `--depth 1`），`git status --short` 无输出。
2. 写入 `README.md`，`git diff -- README.md` 给用户看，等确认。
3. `git add README.md`；`git show --stat HEAD` 只有 README.md 才 `git push origin HEAD`。
4. 页面验收：H1、目录展开、锚点跳转、徽章出图、回链回位。

失败处理（non-fast-forward、403、误提交、徽章不出图、页面没刷新）见 `references/rules.md` 末节。

## 交付三行

档位与依据（文件数／目录数／文档数）｜省略或保留的可选元素、留下的 WARN｜commit 短哈希 + 仓库链接 + 验收项。

## 不做

不 force push、不推非默认分支、不推他人仓库；不生成许可、致谢、联系方式、友链、点 star 号召（用户点名才加）；不写装饰图、进度条、访问计数。
