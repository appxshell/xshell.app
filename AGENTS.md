# xshell.app

The App X Shell website (xshell.app, English at `/` and Chinese at `/zh/`), plus the brand system in `brand/` and the
roadmap. Astro, deployed to GitHub Pages by `.github/workflows/deploy.yml`.

Before changing anything, load the organization's skills: `bunx skills add appxshell/skills` (and `bunx skills add longbridge/nsh` for NSH work). They teach how to work at each stage. The rules (branches, commits, pull requests, languages, releases, names) are written only in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md); this file adds only what is particular to this repository.

## Commands

Bun 1.5 or later runs everything (`bunfig.toml`); Node.js is not needed.

- `bun install --frozen-lockfile`: installs the site and the packages in `packages/*`, a Bun workspace, from `bun.lock`.
  Installing also turns on `.githooks/pre-commit`, which fixes lint and formats staged files on every commit. In a
  new clone run `bun run check` once first: it generates the Astro types that lint needs.
- `bun run dev`: local site.
- `bun run check`: format, lint and type checks. Astro files are not covered, so also run the build.
- `bun run fix`: fixes what format and lint can.
- `bun run build`: builds into `dist/`, including the docs.
- `bun run --filter @appxshell/docs-theme tokens`: regenerates the docs theme's colors and product list after `brand/` changes.
- `python3 -I brand/tools/social.py brand/products.json <out> <id>`: regenerates a social preview.

## Working here

- Every page exists in English and Chinese; a change to one is a change to both (`src/i18n/`).
- `TRADEMARKS.md` and `TRADEMARKS.zh.md` are rendered as they are at `/trademarks/` and `/zh/trademarks/`; change both
  together.
- Docs pages are in `content/docs/`, English `page.mdx` and Chinese `page.zh.mdx`, with `meta.json` and `meta.zh.json`
  for the order. Docs code is in `src/docs/`; the shared look is `packages/docs-theme/`, used by every project's docs
  site, so keep project-specific things out of it.
- `brand/` is the source of truth for names, colors, and logos (`naming.md`, `tokens.json`, `products.json`); the
  site and other repositories take them from here.

## Constraints

- DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product; say so wherever DSH is described.
- "App X Shell" and its logo are not licensed under Apache-2.0 (see `NOTICE` and `brand/`).

## Where to read

- [brand/README.md](brand/README.md), [ROADMAP.md](ROADMAP.md), [TRADEMARKS.md](TRADEMARKS.md)
