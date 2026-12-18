# App X Shell 品牌规范

App X Shell 给常用应用做原生、好用的壳。母品牌只有一个，壳会越来越多，所以这套规范的重点是一条公式：**新壳照着套，就自动长得像一家人。**

本页是 v0.2 草案（2026-12-18）。标志方向 B “两壳相合”已选定；母品牌改为黑白灰，颜色只留给各个壳。

## 一句话公式

> **左壳是墨，母品牌右壳是灰；每个壳右壳上下两条线各一色，大图上连成渐变。**

- **左壳**：永远是 `ink`。它代表 App X Shell 这个平台，所有产品共用。
- **母品牌右壳**：`neutral` 中性灰。母品牌整体只有黑、白、灰，不用彩色。
- **壳的右壳**：每个壳有一对颜色，上色和下色。标准标里，右壳上半条线用上色，下半条线用下色；应用图标和大尺寸展示时，右壳用从上色到下色的渐变。
- **中间不放符号**：两壳相合成一个 X，产品之间只靠颜色对和名字区分。
- **字标**：`<名称> Shell`。名称加粗用 `ink`，“Shell”常规字重用 `ink-muted`。

## 产品一览

| 产品 | 字标 | 颜色 | 站点 | 仓库 | 状态 |
|---|---|---|---|---|---|
| 母品牌 | App X Shell | 黑白灰：左壳 `ink`，右壳 `neutral` | xshell.app | appxshell/xshell.app | 已定 |
| dsh | dsh Shell | 天蓝到靛蓝：`dsh-top` → `dsh-bottom` | dsh.xshell.app | appxshell/dsh-shell | 首发 |
| Link | Link Shell | 翠绿到湖蓝：`link-top` → `link-bottom` | link.xshell.app | appxshell/link-shell | 与 dsh 并行 |
| Browser | Browser Shell | 品紫到蓝紫：`browser-top` → `browser-bottom` | browser.xshell.app | 排到再建 | 候选 |
| Notes | Notes Shell | 琥珀到朱橙：`notes-top` → `notes-bottom` | notes.xshell.app | 排到再建 | 候选 |

`ui.xshell` 是组件库，不是一个壳：它只用母品牌的标志加文字名，不分配颜色对。

## 文件

- `assets/`：所有标志、字标组合、应用图标，浅色和深色各一套（`<id>-mark`、`<id>-mark-gradient`、`<id>-lockup`、`<id>-icon`、`<id>-icon-small`，深色加 `-dark`）。母品牌没有渐变版。
- `products.json`：产品登记表，名称、颜色对、域名、仓库都在这里。
- `tools/gen.py`：生成脚本。`python3 brand/tools/gen.py brand/products.json brand/assets`
- `tokens.json`：颜色、字体、间距、圆角、标志尺寸。
- 章节：[命名](naming.md)、[标志与图标](logo.md)、[展示形式](display.md)、[新增一个壳](extend.md)、[路线图](../ROADMAP.md)。

改颜色或加新壳，改 `products.json` 再重新生成，不要手改 SVG。

## 用色

- 一个画面里只出现一个壳的颜色对，加上黑白灰。母品牌的地方（xshell.app 首页、组织主页）只用黑白灰。
- 颜色对只用在图形上：标志、图标、站点的强调细条和色块。正文用 `ink`，次要文字用 `ink-muted`。
- 浅色下每个颜色作为图形在 `paper` 上都至少 3:1，但多数不到 4.5:1，不能写小字；写字时用 `ink`。
- 深色主题用每个颜色的深色值，左壳变成浅色（`ink` 的深色值）。

## 这些规范用在哪里

| 部分 | 用在哪里 | 不管哪里 |
|---|---|---|
| 标志、字标组合、应用图标 | 所有地方：应用、官网、仓库、商店、文档 | 不变 |
| 颜色对、`neutral` | 标志和图标；官网和各产品站点的强调色 | 应用界面的强调色由 ui.xshell 和系统决定 |
| 字体与字号（`文字` 这一组） | xshell.app 官网、`<id>.xshell.app` 产品站点、README 头部、发布图和演示稿这类品牌物料 | 不用在应用界面里 |
| 字标字号（`字标` 这一组） | 字标组合里的文字，任何地方都一样 | 不变 |
| 间距、圆角 | 官网和产品站点的卡片、页眉；`radius-icon` 用于自己画圆角的应用图标 | 应用界面的间距和圆角由 ui.xshell 决定 |

应用里的字体字号跟随各平台系统（iOS 用 SF、Windows 用 Segoe UI、Android 用 Roboto 等），由 ui.xshell 定义。以后 ui.xshell 可以参考这里的官网字号做一套“内置风格”，但两者不绑定。

## 字体

不做自有字体，跟随系统：`sans` 族。字标用 28px（以 64px 标高为准），名称 650、“Shell” 400。正式发布前，把字标里的文字转成轮廓，避免各系统字体不同导致字标变样。
