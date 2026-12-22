import { defineI18n } from "fumadocs-core/i18n";

/** Docs languages, matching the rest of the site: English at /docs, Simplified Chinese at /zh/docs. */
export const i18n = defineI18n({
  defaultLanguage: "en",
  languages: ["en", "zh"],
  hideLocale: "default-locale",
});

export type DocsLang = (typeof i18n.languages)[number];
