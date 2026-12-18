# xshell.app

The App X Shell website (xshell.app, English at `/` and Chinese at `/zh/`), plus the brand system in `brand/` and the
roadmap. Astro, deployed to GitHub Pages by `.github/workflows/deploy.yml`.

Before changing anything, load the organization's skills: `npx skills add appxshell/skills` (and `npx skills add longbridge/nsh` for NSH work). They cover setup, docs, commits and pull requests, releases, and App X Shell names and brand. The same rules for people are in [CONTRIBUTING](https://github.com/appxshell/.github/blob/main/CONTRIBUTING.md).

## Commands

- `npm ci`: installs from `package-lock.json`.
- `npm run dev`: local site.
- `npm run build`: builds into `dist/`; it is the only check so far.
- `python3 -I brand/tools/social.py brand/products.json <out> <id>`: regenerates a social preview.

## Working here

- Every page exists in English and Chinese; a change to one is a change to both (`src/i18n/`).
- `brand/` is the source of truth for names, colors, and logos (`naming.md`, `tokens.json`, `products.json`); the
  site and other repositories take them from here.
- Pull requests only, English commits; workflow files are changed by a maintainer.

## Constraints

- DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product; say so wherever DSH is described.
- "App X Shell" and its logo are not licensed under Apache-2.0 (see `NOTICE` and `brand/`).

## Where to read

- [brand/README.md](brand/README.md), [ROADMAP.md](ROADMAP.md)
