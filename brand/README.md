# App X Shell brand guidelines

English | [简体中文](README.zh.md)

App X Shell builds native, easy-to-use shells for the apps people use every day. There is one parent brand and more and more shells, so these guidelines come down to one formula: **follow it for a new shell and it automatically looks like part of the family.**

This page is the v0.3 draft (2026-12-18). Mark direction B, "two shells meeting", is chosen. The parent brand uses black, white and gray; each shell uses one solid color.

## The formula

> **The left shell is ink, the right shell changes color: gray for the parent brand, one solid color for each shell.**

- **Left shell**: always `ink`. It stands for the App X Shell platform and is shared by every product.
- **Right shell**: `neutral` gray for the parent brand, so the whole mark is black, white and gray. Each shell uses its own product color, one solid color, no gradients.
- **Nothing in the middle**: the two shells meet as one X. Products are told apart only by color and name.
- **Wordmark**: `<Name> Shell`. The name is capitalized, and abbreviations are all caps (DSH). The name is bold in `ink`; "Shell" is regular weight in `ink-muted`.

## Products

| Product      | Wordmark      | Color                                                          | Site               | Repository             | Status        |
| ------------ | ------------- | -------------------------------------------------------------- | ------------------ | ---------------------- | ------------- |
| Parent brand | App X Shell   | Black, white and gray: left shell `ink`, right shell `neutral` | xshell.app         | appxshell/xshell.app   | Set           |
| DSH          | DSH Shell     | `dsh` DeepSeek blue #4D6BFE                                    | dsh.xshell.app     | appxshell/dsh-shell    | First release |
| Browser      | Browser Shell | `browser` fast blue                                            | browser.xshell.app | Created when scheduled | Candidate     |
| Notes        | Notes Shell   | `notes` page amber                                             | notes.xshell.app   | Created when scheduled | Candidate     |

DSH uses DeepSeek's brand blue because DSH Shell is a client for DeepSeek Harness. The mark itself carries no DeepSeek whale or other DeepSeek logo. DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product. `ui.xshell` and `link.xshell` are the platform layer, not shells: apps are built on them, and neither is an app you install. They use the parent brand's mark with a text name, get no product color and no app icon, and stay black, white and gray. The naming rules for them are in [Naming](naming.md).

## Files

- `assets/`: every mark, lockup and app icon, one light and one dark set (`<id>-mark`, `<id>-lockup`, `<id>-icon`, `<id>-icon-small`, `<id>-app-capsule`, `<id>-app-element`, with `-dark` for dark).
- `products.json`: the product registry with names, product colors, domains and repositories.
- `tools/gen.py`: the generator. `python3 brand/tools/gen.py brand/products.json brand/assets`
- `tools/glyphs.json`, `tools/outline.py`: letter outlines used in app icons (Inter Bold, SIL OFL 1.1) and the script that makes them, so no font needs to be installed to generate icons.
- `tokens.json`: colors, type, spacing, radii and mark sizes.
- `tools/social.py`, `assets/social/`: GitHub social preview images (1280×640 PNG) for repositories. `python3 brand/tools/social.py brand/products.json brand/assets/social [id ...]`, then upload in the repository's Settings → General → Social preview.
- Chapters (Chinese): [Naming](naming.md), [Mark and icons](logo.md), [Display forms](display.md), [Adding a shell](extend.md), [Roadmap](../ROADMAP.md).

To change a color or add a shell, edit `products.json` and regenerate. Don't edit the SVGs by hand.

## Color

- Only one product color appears in a view, together with black, white and gray. Parent-brand places (the xshell.app homepage, the organization profile) use only black, white and gray; product colors appear only on each shell's own mark.
- Product colors are for graphics only: marks, icons, and the thin accent bar on sites. Body text uses `ink`, secondary text uses `ink-muted`.
- Inside an app, a shell's product color is its accent color under ui.xshell's brand theme: filled buttons, switches, selection and focus. Under a platform theme (Apple, WinUI, Material) the accent follows the system instead. Where the accent would set text, ui.xshell adjusts it until it passes its contrast checks, so the product color itself still never sets small text.
- In light mode every product color reaches at least 3.5:1 as a graphic on `paper`, but none reaches 4.5:1, so don't use them for small text; use `ink` for text.
- Dark mode uses each color's dark value, and the left shell turns light (the dark value of `ink`).

## Where these rules apply

| Part                                  | Where it applies                                                                                                                                                         | Where it doesn't                                                                  |
| ------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| Mark, lockup, app icons               | Everywhere: apps, website, repositories, stores, docs                                                                                                                    | Unchanged                                                                         |
| Product colors, `neutral`             | Marks and icons; the accent bar on the website and product sites; the accent color inside each shell's app under ui.xshell's brand theme                                 | Under platform themes, accent colors inside apps follow the system                |
| Type and sizes (the `text` group)     | The xshell.app website, `<id>.xshell.app` product sites, README headers, launch images, slides and other brand material                                                  | Not inside apps                                                                   |
| Wordmark sizes (the `wordmark` group) | The text in lockups, the same everywhere                                                                                                                                 | Unchanged                                                                         |
| Spacing, radii                        | Cards and headers on the website and product sites; `radius-icon` for app icons that draw their own corners; spacing and radii inside apps under ui.xshell's brand theme | Under platform themes, spacing and radii inside apps come from the platform theme |

Type inside apps follows each platform's system font (SF on iOS, Segoe UI on Windows, Roboto on Android and so on), as defined by ui.xshell. ui.xshell's brand theme takes its colors, radii and spacing from these tokens; type sizes inside apps stay ui.xshell's own type scale.

## Typeface

There is no custom typeface; the system `sans` stack is used. The wordmark is 28px (against a 64px mark height), with the name at weight 650 and "Shell" at 400. Before a public release, convert the wordmark text to outlines so it looks the same on every system.
