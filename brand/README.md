# App X Shell 品牌规范

App X Shell 给常用应用做原生、好用的壳。母品牌只有一个，壳会越来越多，所以这套规范的重点是一条公式：**新壳照着套，就自动长得像一家人。**

本页是 v0 草案（2026-12-18）。标志方向 B “两壳相合”已选定。

## 一句话公式

> **左壳不变，右壳换色；图标里，两壳托着产品记号。**

- **左壳**：永远是 `ink`。它代表 App X Shell 这个平台，所有产品共用。
- **右壳**：母品牌用 `brand`（品牌橙），每个壳用自己的产品色（`dsh`、`link`……）。
- **记号**：只出现在应用图标里，放在两壳中间，一个壳一个简单几何形。
- **字标**：`<名称> Shell`。名称加粗用 `ink`，“Shell”常规字重用 `ink-muted`。

## 产品一览

| 产品 | 字标 | 产品色 | 记号 | 站点 | 仓库 | 状态 |
|---|---|---|---|---|---|---|
| 母品牌 | App X Shell | `brand` 品牌橙 | 无（两壳相合成 X） | xshell.app | appxshell/xshell.app | 已定 |
| dsh | dsh Shell | `dsh` 信号蓝 | 实心圆点：一次对话、一个正在工作的助手 | dsh.xshell.app | appxshell/dsh-shell | 首发 |
| Link | Link Shell | `link` 连接青 | 两点一线：两台设备连在一起 | link.xshell.app | appxshell/link-shell | 与 dsh 并行 |
| Browser | Browser Shell | `browser` 窗口紫 | 空心方框：一个窗口 | browser.xshell.app | 排到再建 | 候选 |
| Notes | Notes Shell | `notes` 纸页琥珀 | 三条短线：一页文字 | notes.xshell.app | 排到再建 | 候选 |

`ui.xshell` 是组件库，不是一个壳：它只用母品牌的标志加文字名，不分配产品色。

## 文件

- `assets/`：所有标志、字标组合、应用图标，浅色和深色各一套（`<id>-mark`、`<id>-lockup`、`<id>-icon`、`<id>-icon-small`，深色加 `-dark`）。
- `products.json`：产品登记表，名称、产品色、记号、域名、仓库都在这里。
- `tools/gen.py`：生成脚本。`python3 brand/tools/gen.py brand/products.json brand/assets`
- `tokens.json`：颜色、字体、间距、圆角、标志尺寸。
- 章节：[命名](naming.md)、[标志与图标](logo.md)、[展示形式](display.md)、[新增一个壳](extend.md)、[路线图](../ROADMAP.md)。

改颜色或加新壳，改 `products.json` 再重新生成，不要手改 SVG。

## 用色

- 一个画面里只出现一种产品色，加上 `ink` 和 `paper`。母品牌橙只在母品牌出现的地方用。
- 产品色用在图形上：标志、图标、站点的强调色块。正文用 `ink`，次要文字用 `ink-muted`。
- `link`、`notes` 和 `brand` 在浅色下不到 4.5:1，不能写小字；写字时用 `ink`。
- 深色主题用每个颜色的深色值，左壳变成浅色（`ink` 的深色值）。

## 字体

不做自有字体，跟随系统：`sans` 族。字标用 28px（以 64px 标高为准），名称 650、“Shell” 400。正式发布前，把字标里的文字转成轮廓，避免各系统字体不同导致字标变样。
