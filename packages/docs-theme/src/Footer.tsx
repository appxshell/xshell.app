import type { ReactNode } from 'react';

import { type Lang, strings } from './i18n';
import { Mark } from './Mark';

export interface FooterProps {
  lang?: Lang;
  /** A line that must appear on this site, such as the DSH Shell disclaimer. */
  note?: ReactNode;
}

/** The footer from xshell.app: the mark, "Made by App X Shell", and the trademark rules. */
export function Footer({ lang = 'en', note }: FooterProps) {
  const s = strings[lang];
  const trademarks = lang === 'zh' ? 'https://xshell.app/zh/trademarks/' : 'https://xshell.app/trademarks/';
  return (
    <footer className="mt-10 flex flex-wrap items-center justify-between gap-x-6 gap-y-2 border-t border-fd-border pt-6 text-[13px] text-fd-muted-foreground">
      <span className="inline-flex items-center gap-2">
        <Mark size={18} stroke={8} />
        {s.by}
      </span>
      <span>
        {note ? <>{note} </> : null}
        <a className="underline underline-offset-2 hover:text-fd-foreground" href={trademarks}>
          {s.trademarks}
        </a>
      </span>
    </footer>
  );
}
