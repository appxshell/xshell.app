import { Mark } from './Mark';
import { type ProductId, products } from './products';

export interface WordmarkProps {
  /** Product id from brand/products.json; leave it out for the parent brand. */
  shell?: ProductId;
  /** Text shown in place of the product name, for sites that are not a shell (such as ui.xshell). */
  name?: string;
  /** A short label after the name, such as "Docs". */
  suffix?: string;
}

/** The mark with "<Name> Shell": the name bold in ink, "Shell" regular in ink-muted (brand/naming.md). */
export function Wordmark({ shell = 'xshell', name, suffix }: WordmarkProps) {
  const product = products.find((p) => p.id === shell);
  return (
    <span className="inline-flex items-center gap-2 text-[15px] tracking-[-0.01em]">
      <Mark size={22} stroke={7.5} />
      {name ? (
        <span className="font-[650] text-fd-foreground">{name}</span>
      ) : (
        <span>
          <span className="font-[650] text-fd-foreground">{product?.name}</span>{' '}
          <span className="text-fd-muted-foreground">Shell</span>
        </span>
      )}
      {suffix ? <span className="text-fd-muted-foreground">{suffix}</span> : null}
    </span>
  );
}
