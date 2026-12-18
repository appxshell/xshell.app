/** 官网的中英文案。英文在 `/`，简体中文在 `/zh/`。产品名称不翻译。 */
export type Lang = 'en' | 'zh';
export const langs: Lang[] = ['en', 'zh'];
export const htmlLang: Record<Lang, string> = { en: 'en', zh: 'zh-CN' };

const base = import.meta.env.BASE_URL.replace(/\/$/, '');
/** 某个语言的首页路径。 */
export const home = (lang: Lang) => (lang === 'en' ? `${base}/` : `${base}/zh/`);
/** 某个语言的商标规则页路径。 */
export const trademarksPath = (lang: Lang) => `${home(lang)}trademarks/`;
/** 某个语言的文档首页路径（Fumadocs，见 src/docs）。 */
export const docsPath = (lang: Lang) => `${home(lang)}docs`;

type Shell = { desc: string; status: string };
type Item = [string, string];
type Stage = { k: string; h: string; p: string; now?: boolean };

export type Dict = {
  title: string;
  description: string;
  homeLabel: string;
  switchLabel: string;
  switchTo: Lang;
  nav: { products: string; principles: string; platforms: string; stack: string; roadmap: string; docs: string };
  hero: { eyebrow: string; h1: string; lead: string; primary: string; secondary: string };
  products: { label: string; h2: string; sub: string };
  shells: Record<string, Shell>;
  principles: { label: string; h2: string; sub: string; items: Item[] };
  platforms: { label: string; h2: string; sub: string; items: Item[] };
  stack: { label: string; h2: string; sub: string; shells: string; link: string; ui: string; nsh: string };
  roadmap: { label: string; h2: string; sub: string; items: Stage[] };
  footer: { by: string; note: string; trademarks: string };
  trademarks: { title: string; description: string };
};

export const t: Record<Lang, Dict> = {
  en: {
    title: 'App X Shell · Native, easy-to-use shells for the apps you use',
    description:
      'App X Shell turns the services you use every day into native apps that feel right on phone, computer and browser. Open source, Apache-2.0.',
    homeLabel: 'App X Shell home',
    switchLabel: '中文',
    switchTo: 'zh',
    nav: { products: 'Products', principles: 'Principles', platforms: 'Platforms', stack: 'Stack', roadmap: 'Roadmap', docs: 'Docs' },
    hero: {
      eyebrow: 'xshell.app · Open source · Apache-2.0',
      h1: 'Native, easy-to-use shells for the apps you use.',
      lead:
        'Each shell does one thing: it turns one service you use every day into a native app that feels right on your phone, computer and browser. The interface follows each platform, and your devices connect directly.',
      primary: 'See the first shell',
      secondary: 'Follow on GitHub',
    },
    products: {
      label: 'Products',
      h2: 'One app, one shell.',
      sub: 'Each shell has its own repository, its own domain and its own color. DSH Shell comes first, with the Link Shell connectivity layer built alongside it.',
    },
    shells: {
      dsh: {
        desc: 'Brings the web features of DeepSeek Harness to every device, with the same flow on phone, computer and browser.',
        status: 'First, in development',
      },
      link: {
        desc: 'Devices connect directly and fall back to a relay when they can’t. With one computer or server online, all your devices can reach each other, and you can host it yourself.',
        status: 'Alongside DSH',
      },
      browser: {
        desc: 'A cross-platform browser shell, still being evaluated. The second shell will be this or Notes.',
        status: 'Candidate',
      },
      notes: { desc: 'A notes shell that works the same everywhere, still being evaluated.', status: 'Candidate' },
    },
    principles: {
      label: 'Principles',
      h2: 'Useful beats flashy.',
      sub: 'Every shell is built to these four rules.',
      items: [
        ['Follow the system', 'Each platform keeps its own look and habits. No one look is forced on all of them.'],
        ['Same on every device', 'The same task takes the same steps on every device, so you never relearn it.'],
        ['Direct between devices', 'Data moves directly between your devices. The public relay only steps in when they can’t connect.'],
        ['Fully open source', 'The code is Apache-2.0, and you can host the connection service yourself.'],
      ],
    },
    platforms: {
      label: 'Platforms',
      h2: 'Six targets, one way to use it.',
      sub: 'Five native platforms plus the web, for every shell.',
      items: [
        ['iOS', 'iPhone and iPad'],
        ['Android', 'Phones and tablets'],
        ['macOS', 'Native windows and menus'],
        ['Windows', 'Native windows and tray'],
        ['Linux', 'Major desktop environments'],
        ['Web', '<id>.xshell.app'],
      ],
    },
    stack: {
      label: 'Stack',
      h2: 'Thin shells on three shared layers.',
      sub: 'Each shell writes only its own part. Connectivity, interface and native features are shared.',
      shells: 'Shells',
      link: 'Direct device connections built on iroh, with a public relay when hole punching fails, and a relay you can host yourself.',
      ui: 'Interface components and the app template, moving over from shadcn-nsh. Theming and customization live here.',
      nsh: 'Native windows, updates, navigation and system features.',
    },
    roadmap: {
      label: 'Roadmap',
      h2: 'Moved by done criteria, not dates.',
      sub: 'Each stage finishes one thing we can verify before the next one starts.',
      items: [
        { k: 'Stage 0 · Now', h: 'Foundations', p: 'Website, brand guidelines and the app template; one DSH conversation working on all six targets.', now: true },
        { k: 'Stage 1', h: 'Ship DSH Shell', p: 'Sessions, streaming chat, tool approval and file changes, installable everywhere.' },
        { k: 'Stage 2', h: 'The second shell', p: 'Pick Browser or Notes and go through the add-a-shell process once.' },
        { k: 'Stage 3', h: 'Growth and community', p: 'Optional sync, more shells, and outside contributions.' },
      ],
    },
    footer: {
      by: 'Made by App X Shell · Apache-2.0',
      note: 'DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product.',
      trademarks: 'Trademarks',
    },
    trademarks: {
      title: 'Trademark guidelines · App X Shell',
      description: 'How the App X Shell names and logos can be used, and how a fork renames itself.',
    },
  },
  zh: {
    title: 'App X Shell · 给常用应用做原生、好用的壳',
    description: 'App X Shell 把常用的服务做成在手机、电脑和浏览器上都顺手的原生应用。开源，Apache-2.0。',
    homeLabel: 'App X Shell 首页',
    switchLabel: 'English',
    switchTo: 'en',
    nav: { products: '产品', principles: '原则', platforms: '平台', stack: '结构', roadmap: '路线', docs: '文档' },
    hero: {
      eyebrow: 'xshell.app · 开源 · Apache-2.0',
      h1: '给常用应用做原生、好用的壳。',
      lead: '每个壳只做一件事：把你常用的一项服务，做成在手机、电脑和浏览器上都顺手的原生应用。界面跟随各平台系统，设备之间直接相连。',
      primary: '看看第一个壳',
      secondary: '在 GitHub 上关注',
    },
    products: {
      label: '产品',
      h2: '一个应用，一个壳。',
      sub: '每个壳有自己的仓库、自己的域名和自己的颜色。先做 DSH Shell，连接层 Link Shell 同时推进。',
    },
    shells: {
      dsh: { desc: '把 DeepSeek Harness 的网页能力带到每一台设备，手机、电脑和浏览器同一套用法。', status: '首发，开发中' },
      link: {
        desc: '设备之间直接连通，连不上时走中继。只要有一台电脑或服务器在线，所有设备都能互通，也可以自己部署。',
        status: '与 DSH 同步',
      },
      browser: { desc: '跨端的浏览器壳，还在评估，第二个壳从它和 Notes 中选。', status: '候选' },
      notes: { desc: '各端一致的笔记壳，还在评估。', status: '候选' },
    },
    principles: {
      label: '原则',
      h2: '好用，比花哨重要。',
      sub: '所有壳都按这四条来做。',
      items: [
        ['跟随系统', '每个平台用它自己的样式和操作习惯，不强加一套外观。'],
        ['多端一致', '同一件事在每台设备上步骤相同，换设备不用重新学。'],
        ['设备直连', '数据在你的设备之间直接传，公共中继只在连不上时兜底。'],
        ['完全开源', '代码以 Apache-2.0 开源，连接服务可以自己部署。'],
      ],
    },
    platforms: {
      label: '平台',
      h2: '六个目标，一套用法。',
      sub: '五个原生平台加一个网页版，每个壳都覆盖。',
      items: [
        ['iOS', 'iPhone 与 iPad'],
        ['Android', '手机与平板'],
        ['macOS', '原生窗口与菜单'],
        ['Windows', '原生窗口与托盘'],
        ['Linux', '主流桌面环境'],
        ['网页', '<id>.xshell.app'],
      ],
    },
    stack: {
      label: '结构',
      h2: '壳很薄，底下是共用的三层。',
      sub: '每个壳只写自己那部分，连接、界面和原生能力都共用。',
      shells: '各个壳',
      link: '基于 iroh 的设备直连，打洞失败时走公共中继，也能自己部署中继。',
      ui: '界面组件和应用模板，由 shadcn-nsh 迁移而来，主题和自定义都在这一层。',
      nsh: '原生窗口、更新、导航和系统能力。',
    },
    roadmap: {
      label: '路线',
      h2: '按完成条件推进，不按日期。',
      sub: '每个阶段做完一件能验证的事，再进下一步。',
      items: [
        { k: '阶段 0 · 现在', h: '打基础', p: '官网、品牌规范和应用模板；在六个目标上跑通一次 DSH 对话。', now: true },
        { k: '阶段 1', h: '首发 DSH Shell', p: '会话、流式对话、工具审批和文件改动，各端可安装。' },
        { k: '阶段 2', h: '第二个壳', p: '在 Browser 和 Notes 中选一个，走一遍新增一个壳的流程。' },
        { k: '阶段 3', h: '扩展与社区', p: '可选同步、更多的壳，开放外部贡献。' },
      ],
    },
    footer: {
      by: 'App X Shell 出品 · Apache-2.0',
      note: 'DSH Shell 基于 DeepSeek Harness 构建，不是 DeepSeek 官方产品。',
      trademarks: '商标规则',
    },
    trademarks: {
      title: '商标使用规则 · App X Shell',
      description: 'App X Shell 的名称和标志可以怎么用，fork 要怎么改名。',
    },
  },
};
