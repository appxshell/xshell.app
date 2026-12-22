import { Footer } from '@appxshell/docs-theme';
import { type SerializedPageTree, useFumadocsLoader } from 'fumadocs-core/source/client';
import type { TOCItemType } from 'fumadocs-core/toc';
import { DocsLayout } from 'fumadocs-ui/layouts/docs';
import {
  DocsDescription,
  DocsPage,
  DocsTitle,
  MarkdownCopyButton,
  ViewOptionsPopover,
} from 'fumadocs-ui/layouts/docs/page';

import type { DocsLang } from './i18n';
import { baseOptions } from './layout.shared';
import { Provider, type ProviderProps } from './provider';

export interface DocsProps extends ProviderProps {
  tree: SerializedPageTree;
  title: string;
  description?: string;
  toc: TOCItemType[];
  markdownUrl: string;
  githubUrl: string;
}

const dshNote = {
  en: 'DSH Shell is built on DeepSeek Harness and is not an official DeepSeek product.',
  zh: 'DSH Shell 基于 DeepSeek Harness 构建，不是 DeepSeek 官方产品。',
};

/** The React island of docs pages; the page content comes in as children. */
export function Docs({ tree, title, description, toc, markdownUrl, githubUrl, children, ...props }: DocsProps) {
  const data = useFumadocsLoader({ tree });
  const lang = props.lang as DocsLang;

  return (
    <Provider {...props}>
      <DocsLayout {...baseOptions(lang)} tree={data.tree}>
        <DocsPage toc={toc} footer={{ children: <Footer lang={lang} note={dshNote[lang]} /> }}>
          <DocsTitle>{title}</DocsTitle>
          <DocsDescription>{description}</DocsDescription>
          <div className="-mt-4 flex flex-row items-center gap-2 border-b pb-6">
            <MarkdownCopyButton markdownUrl={markdownUrl} />
            <ViewOptionsPopover markdownUrl={markdownUrl} githubUrl={githubUrl} />
          </div>
          {children}
        </DocsPage>
      </DocsLayout>
    </Provider>
  );
}
