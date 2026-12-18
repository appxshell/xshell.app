import brand from '../../brand/products.json';

type Color = { light: string; dark: string };
type Product = (typeof brand.products)[number];

/** 官网上每个壳的说明与状态；名称、颜色、域名都取自 brand/products.json。 */
const copy: Record<string, { desc: string; status: string; live: boolean }> = {
  dsh: {
    desc: '把 DeepSeek Harness 的网页能力带到每一台设备，手机、电脑和浏览器同一套用法。',
    status: '首发，开发中',
    live: true,
  },
  link: {
    desc: '设备之间直接连通，连不上时走中继。只要有一台电脑或服务器在线，所有设备都能互通，也可以自己部署。',
    status: '与 DSH 同步',
    live: true,
  },
  browser: {
    desc: '跨端的浏览器壳，还在评估，第二个壳从它和 Notes 中选。',
    status: '候选',
    live: false,
  },
  notes: {
    desc: '各端一致的笔记壳，还在评估。',
    status: '候选',
    live: false,
  },
};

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
    ...copy[p.id],
  }));

export const palette = {
  paper: brand.paper as Color,
  ink: brand.ink as Color,
  muted: brand.secondary as Color,
  neutral,
};
