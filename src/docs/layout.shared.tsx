import { uiTranslations } from 'fumadocs-ui/i18n';
import { xshellLayout, zhTranslations } from '@appxshell/docs-theme';
import { i18n, type DocsLang } from './i18n';

export const translations = i18n
  .translations()
  .extend(uiTranslations())
  .add({ en: { displayName: 'English' } })
  .preset('zh', zhTranslations);

export function baseOptions(lang: DocsLang = 'en') {
  return xshellLayout({ lang });
}
