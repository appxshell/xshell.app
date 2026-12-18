# xshell.app

App X Shell 的官网与项目级内容：官网 xshell.app、交互与布局规范、路线图、品牌资源（logo、字标）、提案，以及许可与商标说明。

各个壳在各自的仓库里，例如 [dsh-shell](https://github.com/appxshell/dsh-shell) 和 [link-shell](https://github.com/appxshell/link-shell)。

## 目录

- [品牌规范](brand/README.md)：标志、字标、应用图标、展示形式，以及新增一个壳的步骤。
- [路线图](ROADMAP.md)

## 官网

官网用 [Astro](https://astro.build) 搭建，源码在 `src/`，推到 `main` 后由 GitHub Actions 自动部署到 GitHub Pages：<https://appxshell.github.io/xshell.app/>。产品名称、颜色和域名都读自 `brand/products.json`。

```sh
npm install
npm run dev      # 本地预览
npm run build    # 产出到 dist/
```

需要 Node 22.23.4 或更高版本。以后把 xshell.app 域名指向 Pages 时，构建时设 `SITE_URL=https://xshell.app` 和 `BASE_PATH=/`。

## 许可

代码与文档以 Apache-2.0 发布。“App X Shell” 名称和 logo 不在 Apache-2.0 授权范围内（见 Apache-2.0 第 6 条）。
