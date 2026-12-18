// @ts-check
import { defineConfig } from 'astro/config';

// 官网域名 xshell.app（仓库里的 CNAME）。要在 https://appxshell.github.io/xshell.app/ 这类子路径下预览时，
// 构建时设 SITE_URL=https://appxshell.github.io、BASE_PATH=/xshell.app 。
const site = process.env.SITE_URL ?? 'https://xshell.app';
const base = process.env.BASE_PATH ?? '/';

export default defineConfig({
  site,
  base,
  trailingSlash: 'ignore',
});
