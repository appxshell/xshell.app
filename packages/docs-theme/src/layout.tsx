import type { BaseLayoutProps } from "fumadocs-ui/layouts/shared";

import { type Lang, strings } from "./i18n";
import { type ProductId, products } from "./products";
import { Wordmark, type WordmarkProps } from "./Wordmark";

export interface XShellLayoutOptions {
  /** Product id from brand/products.json; leave it out for the parent brand (xshell.app). */
  shell?: ProductId;
  /** Name shown in place of the product name, for sites that are not a shell. */
  name?: WordmarkProps["name"];
  lang?: Lang;
  /** Where the wordmark links to. Defaults to the docs home of this language. */
  url?: string;
  /** The GitHub repository, as owner/name. Defaults to the product's repository. */
  repo?: string;
}

/**
 * Shared layout options for every App X Shell docs site: the wordmark in the navigation, a link back to xshell.app, and
 * the GitHub repository. Spread it into DocsLayout or HomeLayout and add your own links.
 */
export function xshellLayout({ shell, name, lang = "en", url, repo }: XShellLayoutOptions = {}): BaseLayoutProps {
  const s = strings[lang];
  const product = products.find((p) => p.id === (shell ?? "xshell"));
  return {
    nav: {
      title: <Wordmark shell={shell} name={name} suffix={s.docs} />,
      url: url ?? (lang === "zh" ? "/zh/docs" : "/docs"),
    },
    githubUrl: `https://github.com/${repo ?? product?.repo ?? "appxshell"}`,
    links: [
      {
        text: s.site,
        url: lang === "zh" ? "https://xshell.app/zh/" : "https://xshell.app/",
        external: true,
      },
    ],
  };
}
