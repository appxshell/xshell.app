# App X Shell 品牌规范

[English](README.md) | 简体中文

App X Shell 给常用应用做原生、好用的壳。母品牌只有一个，壳会越来越多，所以这套规范的重点是一条公式：**新壳照着套，就自动长得像一家人。**

本页是 v0.3 草案（2026-12-18）。标志方向 B “两壳相合”已选定；母品牌用黑白灰，每个壳用一种纯色。

## 一句话公式

> **左壳是墨，右壳换色：母品牌是灰，每个壳一种纯色。**

- **左壳**：永远是 `ink`。它代表 App X Shell 这个平台，所有产品共用。
- **右壳**：母品牌用 `neutral` 中性灰，整体只有黑白灰；每个壳用自己的产品色，一种纯色，不用渐变。
- **中间不放符号**：两壳相合成一个 X，产品之间只靠颜色和名字区分。
- **字标**：`<名称> Shell`。名称首字母大写，缩写全部大写（DSH）；名称加粗用 `ink`，“Shell”常规字重用 `ink-muted`。

## 产品一览

| 产品    | 字标          | 颜色                               | 站点               | 仓库                 | 状态 |
| ------- | ------------- | ---------------------------------- | ------------------ | -------------------- | ---- |
| 母品牌  | App X Shell   | 黑白灰：左壳 `ink`，右壳 `neutral` | xshell.app         | appxshell/xshell.app | 已定 |
| DSH     | DSH Shell     | `dsh` DeepSeek 蓝 #4D6BFE          | dsh.xshell.app     | appxshell/dsh-shell  | 首发 |
| Browser | Browser Shell | `browser` 极速蓝                   | browser.xshell.app | 排到再建             | 候选 |
| Notes   | Notes Shell   | `notes` 纸页琥珀                   | notes.xshell.app   | 排到再建             | 候选 |

DSH 的颜色取 DeepSeek 的品牌蓝，因为 DSH Shell 是 DeepSeek Harness 的客户端。标志本身不放 DeepSeek 的鲸鱼或其他标志。DSH Shell 基于 DeepSeek Harness 构建，不是 DeepSeek 官方产品。`ui.xshell` 和 `link.xshell` 是平台层，不是壳：应用建在它们上面，它们自己不是用户安装的应用。它们只用母品牌的标志加文字名，不分配产品色，不做应用图标，保持黑白灰。命名规则见[命名](naming.md)。

## 文件

- `assets/`：所有标志、字标组合、应用图标，浅色和深色各一套（`<id>-mark`、`<id>-lockup`、`<id>-icon`、`<id>-icon-small`、`<id>-app-capsule`、`<id>-app-element`，深色加 `-dark`）。
- `products.json`：产品登记表，名称、产品色、域名、仓库都在这里。
- `tools/gen.py`：生成脚本。`python3 brand/tools/gen.py brand/products.json brand/assets`
- `tools/glyphs.json`、`tools/outline.py`：应用图标里字母的轮廓（Inter Bold，SIL OFL 1.1）和生成它的脚本，生成图标时不需要装字体。
- `tokens.json`：颜色、字体、间距、圆角、标志尺寸。
- `tools/social.py`、`assets/social/`：仓库在 GitHub 上的分享预览图（Social preview，1280×640 PNG）。`python3 brand/tools/social.py brand/products.json brand/assets/social [id ...]`，生成后在仓库 Settings → General → Social preview 里上传。
- 章节：[命名](naming.md)、[标志与图标](logo.md)、[展示形式](display.md)、[新增一个壳](extend.md)、[路线图](../ROADMAP.md)。

改颜色或加新壳，改 `products.json` 再重新生成，不要手改 SVG。

## 用色

- 一个画面里只出现一种产品色，加上黑白灰。母品牌的地方（xshell.app 首页、组织主页）只用黑白灰，产品色只出现在各个壳自己的标志上。
- 产品色只用在图形上：标志、图标、站点的强调细条。正文用 `ink`，次要文字用 `ink-muted`。
- 在应用里，ui.xshell 的品牌主题下，壳的产品色就是这个应用的强调色：实心按钮、开关、选中和焦点都用它。平台主题（Apple、WinUI、Material）下，强调色仍跟随系统。强调色要用来写字时，ui.xshell 会把它调到通过对比度检查，所以产品色本身仍然不写小字。
- 浅色下每个产品色作为图形在 `paper` 上都至少 3.5:1，但都不到 4.5:1，不能写小字；写字时用 `ink`。
- 深色主题用每个颜色的深色值，左壳变成浅色（`ink` 的深色值）。

## 这些规范用在哪里

| 部分                        | 用在哪里                                                                                                     | 不管哪里                                       |
| --------------------------- | ------------------------------------------------------------------------------------------------------------ | ---------------------------------------------- |
| 标志、字标组合、应用图标    | 所有地方：应用、官网、仓库、商店、文档                                                                       | 不变                                           |
| 产品色、`neutral`           | 标志和图标；官网和各产品站点的强调细条；ui.xshell 品牌主题下各个壳应用里的强调色                             | 平台主题下，应用界面的强调色跟随系统           |
| 字体与字号（`文字` 这一组） | xshell.app 官网、`<id>.xshell.app` 产品站点、README 头部、发布图和演示稿这类品牌物料                         | 不用在应用界面里                               |
| 字标字号（`字标` 这一组）   | 字标组合里的文字，任何地方都一样                                                                             | 不变                                           |
| 间距、圆角                  | 官网和产品站点的卡片、页眉；`radius-icon` 用于自己画圆角的应用图标；ui.xshell 品牌主题下应用界面的间距和圆角 | 平台主题下，应用界面的间距和圆角由平台主题决定 |

应用里的字体字号跟随各平台系统（iOS 用 SF、Windows 用 Segoe UI、Android 用 Roboto 等），由 ui.xshell 定义。ui.xshell 的品牌主题从这里取颜色、圆角和间距；应用里的字号仍用 ui.xshell 自己的字阶。

## 字体

不做自有字体，跟随系统：`sans` 族。字标用 28px（以 64px 标高为准），名称 650、“Shell” 400。正式发布前，把字标里的文字转成轮廓，避免各系统字体不同导致字标变样。
