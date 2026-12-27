<a id="readme-top"></a>

<div align="center">

  <h1 align="center">readme-tiered-builder</h1>

  > *「README 的篇幅该由仓库体积决定，不由作者心情决定。」*

  <p align="center">
    <img src="https://img.shields.io/badge/Version-2.4.0-blue?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Tech-Python-purple?style=flat-square" alt="Tech" />
    <img src="https://img.shields.io/badge/Tiers-3-orange?style=flat-square" alt="Tiers" />
  </p>

  <p align="center">
    <strong>读仓库判体积选档，按真实文件写 README，套骨架、过校验，再推到 GitHub。</strong><br>
    <sub>Read the repo, pick a tier by size, write the README from real files, apply the skeleton, pass the check, then ship it to GitHub.</sub><br>
    <sub>readme · skill · github · documentation · tiered-template</sub>
  </p>

  <p align="center">
    <a href="#workflow">运作方式</a> ·
    <a href="#hard-rules">硬约束</a> ·
    <a href="#tier-judgement">判档标准</a> ·
    <a href="#tier-compare">三档对照</a> ·
    <a href="#check-and-ship">校验与上架</a>
  </p>

</div>

<details>
<summary>Table of Contents</summary>

<ol>
  <li><a href="#workflow">运作方式</a></li>
  <li><a href="#hard-rules">硬约束</a></li>
  <li><a href="#tier-judgement">判档标准</a></li>
  <li><a href="#tier-compare">三档对照</a></li>
  <li><a href="#head-rules">头部规则</a></li>
  <li><a href="#layout-rules">版式规则</a>
    <ul>
      <li><a href="#project-tree">项目结构</a></li>
    </ul>
  </li>
  <li><a href="#check-and-ship">校验与上架</a></li>
</ol>

</details>

<!-- WORKFLOW -->
## <a id="workflow"></a>运作方式

一个给 AI agent 用的 skill：把「写 README」拆成固定六步，走完再交付。每一步都有对应的文件兜底，不靠临场发挥。

1. **判档** —— 用 `scripts/survey_repo.py` 数一遍仓库体积，小仓库直接走基础版，大仓库交给用户选高级版或尊享版。
2. **读材料** —— 现有 README → 其余 `.md` 文档 → 依赖与入口（`package.json`、`pubspec.yaml`、`SKILL.md`、`main.*`）→ 两层目录树 → LICENSE 类型、近 20 条 `git log`、tag；边读边记「块名｜摘要｜出处路径」。
3. **写内容** —— 按仓库内容自己分章、排顺序、取名字、写正文；篇幅随档位，基础版一屏读完，大档不注水。
4. **套版式** —— 复制 `templates/<档位>.md`，占位符全部替换；头部与留白照 `references/examples/<档位>.md` 学，章节一律用自己的。
5. **校验** —— `scripts/check_readme.py` 跑到 0 ERROR，WARN 逐条判断，留下的写一行理由。
6. **上架** —— 完整克隆仓库，写入 `README.md`，把 `git diff` 给用户看过再 push。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- HARD RULES -->
## <a id="hard-rules"></a>硬约束

| # | 约束 |
|---|---|
| H1 | 判小走基础版、不问；判大由用户选档，不回话不写正文 |
| H2 | 每句能回指仓库文件；指不回去的删掉，不用常识补功能、平台、版本号 |
| H3 | 档位元素不混用，只用当前档位那一份骨架 |
| H4 | 校验 0 ERROR 且用户看过 diff 才 push |
| H5 | 上架只改 `README.md`，禁用 `git add -A` / `-a` |

用户点名档位或点名要某个元素时，以用户为准，偏离写进交付说明。交付只报三行：档位与依据｜省略或保留的可选元素、留下的 WARN｜commit 短哈希、仓库链接与验收项。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- TIER JUDGEMENT -->
## <a id="tier-judgement"></a>判档标准

三项指标，任一项落「大」就判大；阈值只决定要不要问用户，不决定用户最后选哪档。

| 指标 | 小 | 大 |
|---|---|---|
| 有效文件数 | ≤ 20 | > 20 |
| 一级有意义目录数 | ≤ 4 | > 4 |
| README 之外的 `.md` 文档数 | ≤ 2 | > 2 |

不计入体积的部分：`.git/`、`node_modules/`、`dist/`、`build/`、`.next/`、`.venv/`、`vendor/`、`__pycache__/`、`target/`，以及图片、字体、音视频、压缩包、`*.lock`。

```bash
python scripts/survey_repo.py <仓库路径>
```

退出码 `0` = 小，走基础版；`2` = 大，停下问用户要高级版还是尊享版；`1` = 路径无效。脚本跑不起来就人工数这三项。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- TIER COMPARE -->
## <a id="tier-compare"></a>三档对照

| 元素 | 基础版 | 高级版 | 尊享版 |
|---|---|---|---|
| H1 | 一级标题写仓库名 | 同基础版 | 居中容器内的居中标题 |
| 概括句 | 加粗一行 | 同基础版 | 容器内 `<strong>` |
| 顶部锚点 | 无 | 无 | `readme-top`，容器外最前 |
| 金句／徽章／译文／关键词／导航 | 无 | 无 | 有，缺素材可省 |
| 折叠目录 | 无 | 有 | 有 |
| 目录锚点 | — | `table-of-contents`，在折叠目录之前 | 不加 |
| 章节 id | 无 | H2、H3 都写 | 同高级版 |
| 章节注释 | 无 | 大写 id 的 HTML 注释 | 同高级版 |
| 回链 | 无 | `back to contents` | `back to top` |

档位元素不混用：选了哪一档，就只用 `templates/` 里那一份骨架。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- HEAD RULES -->
## <a id="head-rules"></a>头部规则

H1 只写仓库名，不加 Emoji、副标题、括号说明。尊享版头部七项顺序固定，没有素材的整行删掉，不留占位文字。

- **金句**：一条，写立场不写用途；换成「功能齐全的 X 工具」还读得通就不合格。
- **徽章**：2–4 个，只放仓库统计（stars／forks／issues／license）与硬事实（平台、技术栈、版本、体积），一律 `?style=flat-square`，结构「标签-值」，没有依据的不写。色值约定：协议版本 `blue`、平台硬件 `red`、量级体积 `orange`、技术栈语言 `purple`、状态维护 `green`。
- **概括句**：加粗一句答「这是什么」，语言随项目主体语言，不与金句同义。
- **译文行**：`<sub>` 对照，中配英、英可配中，不需要这一行就整行删。
- **关键词行**：`<sub>` 小写连字符、中点分隔，只有工具集与 awesome-list 才留。
- **导航行**：3–5 条，只指真实存在的章节，凑不满 3 条整组删。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- LAYOUT RULES -->
## <a id="layout-rules"></a>版式规则

**目录** —— 高级版与尊享版必须有，紧跟头部、在所有章节之前：`<details>` 包 `<ol>`，主项用 `<ol>`、子章节嵌 `<ul>`，最多两级，不用 markdown 列表；条目文字与标题逐字一致，顺序与正文一致。

**章节** —— 高级版与尊享版每个 H2 四件套：大写 id 的 HTML 注释（渲染不可见）、带 `id` 的标题、正文、章末回链。子章节只写带 `id` 的标题，不挂注释与回链。回链统一写成右对齐段落：高级版回 `back to contents`，尊享版回 `back to top`。

**留白** —— 标题与正文之间一个空行；章节之间基础版一个空行，高级版与尊享版两个空行；不写手写分隔线。

**禁止** —— Emoji、中文标题带括号补语、手写分隔线、与项目无关的装饰图、头部七项以外的段落、内联 `style`／`class`（GitHub 会剥掉）。最后一章回链之后直接结束，不生成许可、致谢、联系方式、友链、点 star 号召。

### <a id="project-tree"></a>项目结构

```text
readme-tiered-builder/
├── SKILL.md                    # 六步流程与五条硬约束
├── README.md                   # 本说明文件
├── references/
│   ├── rules.md                # 判档阈值、三档对照、头部与版式细则
│   └── examples/
│       ├── base.md             # 基础版成品示例
│       ├── advanced.md         # 高级版成品示例
│       └── deluxe.md           # 尊享版成品示例
├── scripts/
│   ├── survey_repo.py          # 判档：数文件与文档，给档位建议
│   └── check_readme.py         # 校验：按档位查版式，报 ERROR / WARN
└── templates/
    ├── base.md                 # 基础版骨架
    ├── advanced.md             # 高级版骨架
    └── deluxe.md               # 尊享版骨架
```

目录层级多到读者需要一张图时才写这一块，写就写成树形加一行职责标注，最多三层，注释与真实目录逐行一致。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- CHECK AND SHIP -->
## <a id="check-and-ship"></a>校验与上架

```bash
python scripts/check_readme.py <README.md> --tier base|advanced|deluxe
```

退出码 `0` = 无 ERROR，`1` = 有 ERROR。ERROR 一律改到 0；WARN 逐条判断，留下的写一行理由。人工只核三项事实：金句是立场、徽章有出处、结构树与真实目录一致。

上架四步：完整克隆（不加 `--depth 1`），`git status --short` 无输出 → 写入 `README.md`，`git diff -- README.md` 给用户看并等确认 → `git add README.md`，`git show --stat HEAD` 只有 `README.md` 才 `git push origin HEAD` → 页面验收 H1、目录展开、锚点跳转、徽章出图、回链回位。

| 失败 | 处理 |
|---|---|
| push 被拒 non-fast-forward | `git pull --rebase` 后再推，不 force |
| 无权限 403 | 停，diff 与报错给用户，改走 fork + PR 或由用户授权 |
| 提交里多了别的文件 | `git revert` 并 push 恢复；根因多为浅克隆，换完整克隆 |
| 徽章不出图 | 空格写 `%20`、连字符写 `--`，改完重推 |
| 页面还是旧内容 | 等 1–2 分钟 CDN 刷新，不改文件 |

<p align="right">(<a href="#readme-top">back to top</a>)</p>
