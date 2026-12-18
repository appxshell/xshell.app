// @ts-check
import { defineConfig } from 'astro/config';

// 先部署在 GitHub Pages 的项目地址 https://appxshell.github.io/xshell.app/ 。
// 以后把 xshell.app 域名指过来时，构建时设 SITE_URL=https://xshell.app、BASE_PATH=/ 即可。
const site = process.env.SITE_URL ?? 'https://appxshell.github.io';
const base = process.env.BASE_PATH ?? '/xshell.app';

export default defineConfig({
  site,
  base,
  trailingSlash: 'ignore',
});
