# @appxshell/docs-theme

[English](README.md) | 简体中文

所有 App X Shell 文档站共用的外观，是 [Fumadocs](https://www.fumadocs.dev/docs/astro) Astro 版的主题。它和 xshell.app
一个样子：纸色底、墨色字、细线分割，浅色深色都有。各产品的颜色只用在图形上：标志的右壳和当前页旁边的竖条。

项目怎么接上，见 [xshell.app/zh/docs/docs-sites](https://xshell.app/zh/docs/docs-sites)。

## 里面有什么

| 文件                               | 作用                                                                                                                     |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------ |
| `src/theme.css`                    | Fumadocs 的全部颜色（各层底色、侧边栏、提示框、代码对比）、字体和一些细节，都取自品牌 token。在 `tailwindcss` 之后引入。 |
| `src/tokens.css`                   | 品牌颜色，写成 `--xs-*` 变量，浅色深色两套，再按 `data-shell` 设好 `--xs-accent`。生成的。                               |
| `src/products.ts`                  | 产品 id、名称和仓库。生成的。                                                                                            |
| `src/layout.tsx`                   | `xshellLayout()`：给 `DocsLayout` 的字标、回 xshell.app 的链接和 GitHub。                                                |
| `src/Mark.tsx`、`src/Wordmark.tsx` | 标志和 `<名称> Shell Docs`。                                                                                             |
| `src/Footer.tsx`                   | xshell.app 的页脚，可以加一行说明。                                                                                      |
| `src/i18n.ts`                      | Fumadocs 界面的简体中文。                                                                                                |

## 改颜色

颜色和产品来自 `brand/tokens.json` 和 `brand/products.json`。改完以后运行：

```sh
bun run --filter @appxshell/docs-theme tokens
```

## 现状

xshell.app 的文档通过 Bun workspace 直接使用它。还没发布到 npm（`"private": true`）。
