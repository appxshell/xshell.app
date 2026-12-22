# @appxshell/docs-theme

English | [简体中文](README.zh.md)

The shared look of every App X Shell docs site, as a theme for [Fumadocs](https://www.fumadocs.dev/docs/astro) on
Astro. It matches xshell.app: paper background, ink text, thin lines, light and dark. Each product's color appears
only as a graphic: the right shell of the mark and the bar beside the current page.

How a project uses it is written up at [xshell.app/docs/docs-sites](https://xshell.app/docs/docs-sites).

## What is in it

| File                               | What it does                                                                                                                                  |
| ---------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `src/theme.css`                    | Every Fumadocs color (surfaces, sidebar, callouts, diffs), fonts and a few details, all from the brand tokens. Import it after `tailwindcss`. |
| `src/tokens.css`                   | Brand colors as `--xs-*` variables, light and dark, and `--xs-accent` per `data-shell`. Generated.                                            |
| `src/products.ts`                  | Product ids, names and repositories. Generated.                                                                                               |
| `src/layout.tsx`                   | `xshellLayout()`: wordmark, link to xshell.app and GitHub for `DocsLayout`.                                                                   |
| `src/Mark.tsx`, `src/Wordmark.tsx` | The mark and `<Name> Shell Docs`.                                                                                                             |
| `src/Footer.tsx`                   | The xshell.app footer, with an optional note.                                                                                                 |
| `src/i18n.ts`                      | Simplified Chinese for the Fumadocs interface.                                                                                                |

## Changing colors

Colors and products come from `brand/tokens.json` and `brand/products.json`. After changing them, run:

```sh
bun run --filter @appxshell/docs-theme tokens
```

## Status

Used by the xshell.app docs through a Bun workspace. It is not published to npm yet (`"private": true`).
