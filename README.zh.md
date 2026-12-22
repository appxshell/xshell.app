# xshell.app

[English](README.md) | 简体中文

![App X Shell](docs/social-preview.png)

App X Shell 的官网与项目级内容：官网 xshell.app、交互与布局规范、路线图、品牌资源（logo、字标）、提案，以及许可与商标说明。

各个壳在各自的仓库里，例如 [dsh-shell](https://github.com/appxshell/dsh-shell)。壳底下的平台层也各有仓库：[ui](https://github.com/appxshell/ui) 和 [link](https://github.com/appxshell/link)。

## 目录

- [品牌规范](brand/README.zh.md)：标志、字标、应用图标、展示形式，以及新增一个壳的步骤。
- [路线图](ROADMAP.md)
- [文档主题](packages/docs-theme/README.zh.md)：`@appxshell/docs-theme`，所有项目文档站共用的外观。

## 官网

官网用 [Astro](https://astro.build) 搭建，源码在 `src/`，英文版在 `/`、中文版在 `/zh/`，推到 `main` 后由 GitHub Actions（`.github/workflows/deploy.yml`）自动部署到 GitHub Pages，域名 <https://xshell.app>（见 `public/CNAME`）。产品名称、颜色和域名都读自 `brand/products.json`。

`/docs` 和 `/zh/docs` 的文档用 [Fumadocs](https://www.fumadocs.dev/docs/astro) 搭在同一个 Astro 项目里：页面在 `content/docs/`（英文 `page.mdx`，中文 `page.zh.mdx`），代码在 `src/docs/`，外观来自 `packages/docs-theme/`。

```sh
bun install
bun run dev      # 本地预览
bun run build    # 产出到 dist/
bun run check    # 检查格式、lint 和类型
```

需要 [Bun](https://bun.com) 1.5 或更高版本，不需要 Node.js。

## 许可

代码与文档以 Apache-2.0 发布。“App X Shell” 名称和 logo 不在 Apache-2.0 授权范围内（见 Apache-2.0 第 6 条），可以怎么用见[商标使用规则](TRADEMARKS.zh.md)。
