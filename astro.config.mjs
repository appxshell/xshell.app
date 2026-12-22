// @ts-check
import fumadocs from "@fumadocs/astro";
import tailwindcss from "@tailwindcss/vite";
import { defineConfig } from "astro/config";

// 官网域名 xshell.app（仓库里的 CNAME）。要在 https://appxshell.github.io/xshell.app/ 这类子路径下预览时，
// 构建时设 SITE_URL=https://appxshell.github.io、BASE_PATH=/xshell.app 。
const site = process.env.SITE_URL ?? "https://xshell.app";
const base = process.env.BASE_PATH ?? "/";

export default defineConfig({
  site,
  base,
  trailingSlash: "ignore",
  // 文档站 /docs 和 /zh/docs 用 Fumadocs；样式来自 packages/docs-theme。
  integrations: [fumadocs({ components: "./src/docs/mdx.tsx" })],
  vite: {
    plugins: [tailwindcss()],
  },
});
