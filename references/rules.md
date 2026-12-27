# 判档与版式

## 一、判档

不计入体积：`.git/` `node_modules/` `dist/` `build/` `.next/` `.venv/` `vendor/` `__pycache__/` `target/`，以及图片、字体、音视频、压缩包、`*.lock`。

| 指标 | 小 | 大 |
|---|---|---|
| 有效文件数 | ≤ 20 | > 20 |
| 一级有意义目录数 | ≤ 4 | > 4 |
| README 之外的 `.md` 文档数 | ≤ 2 | > 2 |

三项全落「小」才算小，任一项落「大」即判大。阈值只决定要不要问，不决定用户选哪档。脚本跑不起来就人工数这三项。

## 二、三档对照

| 元素 | 基础版 | 高级版 | 尊享版 |
|---|---|---|---|
| H1 | `# 项目名` | `# 项目名` | `<h1 align="center">`，在居中容器内 |
| 概括句 | 加粗一行 | 同基础版 | 容器内 `<strong>` |
| 顶部锚点 | 无 | 无 | `<a id="readme-top"></a>`，容器外最前 |
| 居中容器 | 无 | 无 | `<div align="center">` |
| 金句／徽章／译文／关键词／导航 | 无 | 无 | 有，可省项见第三节 |
| 折叠目录 | 无 | 有 | 有 |
| 目录锚点 | — | `<a id="table-of-contents"></a>`，在 `<details>` 前 | 不加 |
| 章节 id | 无 | H2、H3 都写 | 同高级版 |
| 章节注释 | 无 | `<!-- ID -->` | 同高级版 |
| 回链 | 无 | `back to contents` → `#table-of-contents` | `back to top` → `#readme-top` |

## 三、头部

H1 只写项目名：不加 Emoji、副标题、括号说明。

### 基础版／高级版

```markdown
# 项目名

**一句话说清这是什么、给谁用。**
```

只有两行，不写立场、不罗列功能。高级版在这两行后接目录锚点与折叠目录；基础版直接进第一章。

### 尊享版

```html
<a id="readme-top"></a>

<div align="center">

  <h1 align="center">项目名</h1>

  > *「一句立场。」*

  <p align="center">
    <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="License" />
    <img src="https://img.shields.io/badge/Tech-TypeScript-purple?style=flat-square" alt="Tech" />
  </p>

  <p align="center">
    <strong>一句话说明这个仓库干什么。</strong><br>
    <sub>English counterpart sentence.</sub><br>
    <sub>keyword-one · keyword-two</sub>
  </p>

  <p align="center">
    <a href="#section-one">章节名</a> ·
    <a href="#section-two">章节名</a> ·
    <a href="#section-three">章节名</a>
  </p>

</div>
```

- **金句**：`> *「…」*`，全文一次；写立场不写用途，换成「功能齐全的 X 工具」还读得通就不合格。
- **徽章**：2–4 个，只放仓库统计（stars／forks／issues／license，链到对应页）与硬事实（平台、技术栈、版本、体积）；一律 `?style=flat-square`，结构「标签-值」，无依据的不写。色值：协议版本 `blue`、平台硬件 `red`、量级体积 `orange`、技术栈语言 `purple`、状态维护 `green`。
- **概括句**：加粗一句答「这是什么」，语言随项目主体语言，不与金句同义。
- **译文行**：`<sub>` 对照，中配英、英可配中，不需要整行删。
- **关键词行**：`<sub>` 小写连字符、中点分隔，工具集与 awesome-list 才留。
- **导航行**：3–5 条，只指真实存在的章节，凑不满 3 条整组删。

## 四、目录

高级版、尊享版必须有，紧跟头部、在所有章节之前；基础版没有。

```html
<details>
<summary>Table of Contents</summary>

<ol>
  <li><a href="#section-one">章节名</a>
    <ul>
      <li><a href="#section-one-sub">子节名</a></li>
    </ul>
  </li>
  <li><a href="#section-two">章节名</a></li>
</ol>

</details>
```

`<ol>` 主项、子章节嵌 `<ul>`，最多两级，不用 markdown 列表；条目文字与标题逐字一致，顺序与正文一致。

## 五、章节与回链

高级版、尊享版每个 H2 四件套：

```markdown
<!-- SECTION ONE -->
## <a id="section-one"></a>章节名

正文。

<p align="right">(<a href="#readme-top">back to top</a>)</p>
```

- 注释写大写 id，渲染不可见；子章节只写 `### <a id="…"></a>章节名`，不挂注释与回链。
- 标题与正文之间一个空行；章节之间高级版、尊享版两个空行，基础版一个空行；不写 `---`、`***`、`<hr>`。
- 回链一律 `<p align="right">(<a href="目标">文字</a>)</p>`，每章末尾一条：高级版 `back to contents` → `#table-of-contents`，尊享版 `back to top` → `#readme-top`。
- 基础版：`## 章节名`，无 id、无注释、无回链。

## 六、项目结构

目录层级多到读者需要一张图时才写，写就写成树形加一行职责标注；不需要就整块不写。

```text
project-name/
├── SKILL.md                    # 主文件：做什么、怎么做
├── README.md                   # 本说明文件
├── references/                 # 补充说明
│   └── guide.md                # 使用指南
└── scripts/                    # 可执行脚本
    └── main.py                 # 入口
```

注释与真实目录逐行一致；最多三层，更深折叠；不列依赖目录与编译产物。

## 七、结尾

最后一章回链之后直接结束。不生成许可、致谢、联系方式、友链、署名版权行，作者一行写进首章。原文已有的实质内容不删：许可义务、隐私说明这类真约定，换成书面章节名后保留。

## 八、共同禁止

Emoji；中文标题带括号补语（英文 `(default)` 一类允许）；手写分隔线；与项目无关的装饰图；头部多出七项以外的段落；内联 `style`／`class`（GitHub 会剥掉）。

## 九、人工自检（只查事实）

| 项 | 通过 | 不通过 |
|---|---|---|
| 出处 | 每句能指回文件 | 凭空补功能、补平台、补版本号 |
| 徽章 | 仓库统计或硬事实，值有出处 | 口号、装饰、编造的数字 |
| 结构树注释 | 与真实目录逐行一致 | 抄模板、列 node_modules |
| 可选元素 | 无素材则省略 | 默认加满全副标 |

## 十、上架失败处理

| 失败 | 处理 |
|---|---|
| push 被拒 non-fast-forward | `git pull --rebase` 后再推，不 force |
| 无权限 403 | 停，diff 与报错给用户，改走 fork + PR 或由用户授权 |
| 提交里多了别的文件 | `git revert` 并 push 恢复；根因多为浅克隆，换完整克隆 |
| 徽章不出图 | 空格写 `%20`、连字符写 `--`，改完重推 |
| 页面还是旧内容 | 等 1–2 分钟 CDN 刷新，不改文件 |
