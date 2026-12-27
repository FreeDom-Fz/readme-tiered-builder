<a id="readme-top"></a>

<div align="center">

  <h1 align="center">baoyu-post-to-x</h1>

  > *「稿子可以自动填，最后那一下必须由人来点。」*

  <p align="center">
    <img src="https://img.shields.io/badge/Version-1.58.1-blue?style=flat-square" alt="Version" />
    <img src="https://img.shields.io/badge/Platform-macOS%20%7C%20Linux%20%7C%20Windows-red?style=flat-square" alt="Platform" />
    <img src="https://img.shields.io/badge/Runtime-Bun-purple?style=flat-square" alt="Runtime" />
    <img src="https://img.shields.io/badge/Tech-TypeScript-purple?style=flat-square" alt="Tech" />
  </p>

  <p align="center">
    <strong>接管你已登录的真实 Chrome，把推文、视频与 Markdown 长文填进 X，发布按钮始终留给人来点。</strong><br>
    <sub>A Chrome/CDP based agent skill that drafts tweets, videos and X Articles for you — publishing always stays manual.</sub><br>
    <sub>twitter · x-articles · chrome-devtools-protocol · agent-skill · bun · typescript</sub>
  </p>

  <p align="center">
    <a href="#features">功能特性</a> ·
    <a href="#getting-started">快速开始</a> ·
    <a href="#usage">使用示例</a> ·
    <a href="#known-limitations">已知边界</a>
  </p>

</div>

<details>
<summary>Table of Contents</summary>

<ol>
  <li><a href="#about-the-project">关于项目</a>
    <ul>
      <li><a href="#built-with">技术栈</a></li>
    </ul>
  </li>
  <li><a href="#features">功能特性</a></li>
  <li><a href="#getting-started">快速开始</a>
    <ul>
      <li><a href="#prerequisites">前置条件</a></li>
      <li><a href="#installation">安装</a></li>
    </ul>
  </li>
  <li><a href="#usage">使用示例</a></li>
  <li><a href="#project-structure">项目结构</a></li>
  <li><a href="#known-limitations">已知边界</a></li>
</ol>

</details>

<!-- ABOUT THE PROJECT -->
## <a id="about-the-project"></a>项目介绍

X 对 Playwright、Puppeteer 这类自动化浏览器有识别与拦截，直接驱动无头浏览器发帖很容易失败。这个技能换了一条路：要么接管用户已经登录的真实 Chrome 窗口，要么用 CDP 控制一个带持久化配置的真实 Chrome，把「写推文、传图、发长文」拆成可校验的步骤交给 Agent 执行。

要点：

* **填得进去**：Agent 能在不手动点的情况下把正文填好、图片和视频传好，绕过 X 对合成粘贴事件的忽略。
* **发得出去但停得住**：发布动作单独摘出来，任何 `Publish` / `Post` / `--submit` 都要用户在当前对话里明确同意才执行。
* **模式不混用**：在 Codex、Claude 等不同宿主里给出明确的通道选择规则（Chrome 插件 / Computer Use / CDP），避免几种浏览器通道交叉使用导致行为不可预期。

适合需要批量写推文、把 Markdown 长文搬上 X Articles、或让 Agent 代做引用转发的场景。

本仓库是 [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) 中 `baoyu-post-to-x`（v1.58.1）的整理收录版本：保留原始脚本与文档结构，重排了本说明文件。原作者：**JimLiu**。

### <a id="built-with"></a>技术栈

* **运行时**：Bun，脚本以 `.ts` 直接执行；无 Bun 时回退 `npx -y bun`
* **语言**：TypeScript
* **浏览器通道**：Chrome DevTools Protocol（直连真实 Chrome，不走无头浏览器）
* **关键依赖**：`baoyu-chrome-cdp`、`baoyu-md`、`marked`、`highlight.js`、`front-matter`、`unified` + `remark`

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- FEATURES -->
## <a id="features"></a>功能特性

* **普通推文**：文字加最多 4 张图片，图片经系统剪贴板真实粘贴上传，绕开 X 对合成事件的忽略。
* **视频推文**：一条文字配一个 MP4 / MOV / WebM，等待转码完成再交还控制权。
* **引用转发**：打开目标推文，写入评论后走引用流程，不触发直接转发。
* **X 长文（Articles）**：Markdown 转 HTML，自动抽取标题与封面，正文图片用 `XIMGPH_N` 占位符定位后再逐张上传。
* **三种执行模式**：Codex Chrome 插件、Chrome Computer Use、CDP 脚本兜底，技能内明确规定选择顺序与禁止混用。
* **发布闸门**：任何对外可见的提交动作都必须先拿到用户确认，脚本侧用 `--submit` 显式开关控制。
* **成稿自检**：长文发布前扫描残留占位符，比对预期图片数量，有异常先报问题再让人点发布。
* **剪贴板工具集**：图片与富文本 HTML 复制、真实粘贴按键、环境与权限自检都能单独调用。

脚本清单：

| 名称 | 作用 |
|------|------|
| `scripts/x-browser.ts` | 普通推文（文字 + 图片），CDP 兜底 |
| `scripts/x-video.ts` | 视频推文，CDP 兜底 |
| `scripts/x-quote.ts` | 带评论的引用转发，CDP 兜底 |
| `scripts/x-article.ts` | 发布 Markdown 长文到 X Articles |
| `scripts/md-to-html.ts` | Markdown 转 HTML，输出标题、封面与图片占位映射 |
| `scripts/copy-to-clipboard.ts` | 把图片或富文本 HTML 写入系统剪贴板 |
| `scripts/paste-from-clipboard.ts` | 向指定应用发送真实粘贴按键 |
| `scripts/check-paste-permissions.ts` | 检查 Chrome、Bun、剪贴板与辅助功能权限 |
| `scripts/x-utils.ts` | 登录态 Cookie 校验与页面操作公共函数 |

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- GETTING STARTED -->
## <a id="getting-started"></a>实用教程

整个技能靠 Bun 跑脚本、靠本机真实 Chrome 承载 X 登录态，把目录放进宿主的 skills 目录即可被调用。

### <a id="prerequisites"></a>前置条件

* 已安装 Google Chrome 或 Chromium（无法识别时用 `X_BROWSER_CHROME_PATH` 指定路径）
* 已安装 `bun`
* 一个已登录 X 的 Chrome 会话：首次运行会打开浏览器，手动登录一次后 cookie 持久化在本地
* 粘贴相关权限：macOS 需在「系统设置 → 隐私与安全性 → 辅助功能」放行终端；Linux 需 `xdotool`（X11）或 `ydotool`（Wayland）

### <a id="installation"></a>安装

1. 把本目录放进宿主 Agent 的 skills 目录，目录名保持 `baoyu-post-to-x`
   ```text
   <宿主 skills 目录>/baoyu-post-to-x/
   ```

2. 安装脚本依赖
   ```bash
   cd scripts && bun install
   ```

3. 运行环境自检（建议首次使用前跑一次）
   ```bash
   ${BUN_X} {baseDir}/scripts/check-paste-permissions.ts
   ```

4. 首次发帖时在弹出的 Chrome 里手动登录 X，登录态会保存到本地 profile，后续复用

`${BUN_X}` 的解析顺序是 `bun` → `npx -y bun`，两者都没有时先装 bun。

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- USAGE -->
## <a id="usage"></a>使用示例

CDP 兜底模式的四条命令，脚本只负责填稿，浏览器会停在待确认状态：

1. 发一条普通推文，最多 4 张图
   ```bash
   ${BUN_X} {baseDir}/scripts/x-browser.ts "Hello!" --image ./photo.png
   ```

2. 发一条视频推文
   ```bash
   ${BUN_X} {baseDir}/scripts/x-video.ts "Check this out!" --video ./clip.mp4
   ```

3. 带评论引用转发
   ```bash
   ${BUN_X} {baseDir}/scripts/x-quote.ts https://x.com/user/status/123 "Great insight!"
   ```

4. 发一篇长文（需要 X Premium），可指定封面
   ```bash
   ${BUN_X} {baseDir}/scripts/x-article.ts article.md --cover ./cover.jpg
   ```

*在 Agent 里使用时不需要记这些命令：技能会先按规则选定模式（用户点名 Chrome 插件或 Computer Use 就照办，否则优先 Computer Use，CDP 只作兜底），再按模式执行填稿、传图、自检，等你确认后才点发布。*

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- PROJECT STRUCTURE -->
## <a id="project-structure"></a>项目结构

```text
baoyu-post-to-x/
├── SKILL.md                    # 技能主文件：模式选择、发布闸门、各模式流程
├── README.md                   # 本说明文件
├── references/                 # 各模式的补充说明与排错细节
│   ├── articles.md             # X Articles 的 frontmatter、输出格式与故障处理
│   └── regular-posts.md        # 普通推文的手动剪贴板流程与图片支持说明
└── scripts/                    # TypeScript 脚本，Bun 直接执行
    ├── x-browser.ts            # 普通推文（文字 + 图片）
    ├── x-video.ts              # 视频推文
    ├── x-quote.ts              # 带评论的引用转发
    ├── x-article.ts            # Markdown 长文发布
    ├── md-to-html.ts           # Markdown 转 HTML 与图片占位映射
    ├── copy-to-clipboard.ts    # 图片 / 富文本写入剪贴板
    ├── paste-from-clipboard.ts # 发送真实粘贴按键
    ├── check-paste-permissions.ts  # 环境与权限自检
    ├── x-utils.ts              # 登录态校验与页面操作公共函数
    ├── *.test.ts               # md-to-html 与 x-utils 的单元测试
    ├── package.json            # 脚本依赖声明
    └── bun.lock                # 依赖锁定文件
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>


<!-- KNOWN LIMITATIONS -->
## <a id="known-limitations"></a>已知边界

* **长文需要 X Premium**：非会员只能发 280 字以内的普通推文，Articles 入口不开放。
* **必须用真实 Chrome**：X 会拦截 Playwright / Puppeteer，技能不提供无头浏览器路径；应用内浏览器也不能用来发 X。
* **登录态在本地**：Cookie 与浏览器配置存放在本机持久化目录，换机器要重新登录。
* **图片数量上限**：单条推文最多 4 张图片，超出需要拆条。
* **代码块会被降级**：X Articles 不支持代码块，Markdown 围栏代码会转成引用块呈现。
* **粘贴依赖系统权限**：macOS 需辅助功能放行，Linux 需装 `xdotool` 或 `ydotool`。
* **视频有转码等待**：普通账号单条 140 秒上限，Premium 60 分钟，处理通常需要 30–60 秒。
* **不代做发布决策**：脚本默认停在成稿状态，未显式传 `--submit` 且未经确认不会点击发布。

<p align="right">(<a href="#readme-top">back to top</a>)</p>
