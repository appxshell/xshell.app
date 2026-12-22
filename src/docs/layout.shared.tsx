import { xshellLayout, zhTranslations } from '@appxshell/docs-theme';
import { uiTranslations } from 'fumadocs-ui/i18n';

import { type DocsLang, i18n } from './i18n';

export const translations = i18n
  .translations()
  .extend(uiTranslations())
  .add({ en: { displayName: 'English' } })
  .preset('zh', zhTranslations);

export function baseOptions(lang: DocsLang = 'en') {
  return xshellLayout({ lang });
}
