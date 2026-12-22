# xshell.app

English | [简体中文](README.zh.md)

![App X Shell](docs/social-preview.png)

The website and project-level content of App X Shell: the xshell.app website, interaction and layout guidelines, the roadmap, brand assets (logo, wordmarks), proposals, and license and trademark notes.

Each shell lives in its own repository, for example [dsh-shell](https://github.com/appxshell/dsh-shell). The platform layer the shells build on has its own repositories too: [ui](https://github.com/appxshell/ui) and [link](https://github.com/appxshell/link).

## Contents

- [Brand guidelines](brand/README.md): mark, wordmark, app icons, display forms, and how to add a new shell.
- [Roadmap](ROADMAP.md) (Chinese)
- [Docs theme](packages/docs-theme/README.md): `@appxshell/docs-theme`, the shared look of every project's docs site.

## Website

The website is built with [Astro](https://astro.build). The source is in `src/`, with English at `/` and Simplified Chinese at `/zh/`. Pushes to `main` are deployed to GitHub Pages by GitHub Actions (`.github/workflows/deploy.yml`) at <https://xshell.app> (see `public/CNAME`). Product names, colors and domains are read from `brand/products.json`.

The docs at `/docs` and `/zh/docs` are built with [Fumadocs](https://www.fumadocs.dev/docs/astro) in the same Astro project: pages are in `content/docs/` (`page.mdx` in English, `page.zh.mdx` in Chinese), the code is in `src/docs/`, and the look comes from `packages/docs-theme/`.

```sh
bun install
bun run dev      # local preview
bun run build    # output in dist/
bun run check    # type, lint and format checks
```

Requires [Bun](https://bun.com) 1.5 or later. Node.js is not needed.

## License

Code and docs are released under Apache-2.0. The "App X Shell" name and logo are not licensed under Apache-2.0 (see section 6 of Apache-2.0); how you may use them is in the [trademark guidelines](TRADEMARKS.md).
