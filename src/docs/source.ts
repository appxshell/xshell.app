import { toFumadocsSource } from '@fumadocs/astro/source';
import { getCollection } from 'astro:content';
import { llms, loader } from 'fumadocs-core/source';

import { i18n } from './i18n';
import { docsRoute } from './shared';

export const source = loader(toFumadocsSource(await getCollection('docs'), await getCollection('meta')), {
  baseUrl: docsRoute,
  i18n,
});

export const docsLlms = llms(source, {
  renderPage: async (page) => `# ${page.data.title} (${page.url})

${await page.data.getText('processed')}`,
});
