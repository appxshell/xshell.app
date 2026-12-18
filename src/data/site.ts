import brand from '../../brand/products.json';

type Color = { light: string; dark: string };
type Product = (typeof brand.products)[number];

/** 已经在做的壳；说明文字在 src/i18n 里。名称、颜色、域名都取自 brand/products.json。 */
const live = new Set(['dsh', 'link']);

export const neutral: Color = { light: brand.neutral.light, dark: brand.neutral.dark };

export const shells = brand.products
  .filter((p: Product) => p.kind === 'shell')
  .map((p: Product) => ({
    id: p.id,
    name: p.name,
    wordmark: p.wordmark,
    domain: p.domain,
    repo: p.repo,
    color: p.color as Color,
    live: live.has(p.id),
  }));

export const palette = {
  paper: brand.paper as Color,
  ink: brand.ink as Color,
  muted: brand.secondary as Color,
  neutral,
};
