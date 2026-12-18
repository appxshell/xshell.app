import type { SVGProps } from 'react';

export interface MarkProps extends Omit<SVGProps<SVGSVGElement>, 'stroke'> {
  /** Size in pixels. */
  size?: number;
  /** Stroke width in the 64-unit grid: 7 for the standard mark, 7.5 below 32px (brand/tokens.json). */
  stroke?: number;
  /** Accessible name; leave it out when the mark sits next to the product name. */
  label?: string;
}

/**
 * The App X Shell mark: two shells meeting as one X. The left shell is always ink; the right shell is
 * --xs-accent, which is neutral gray for the parent brand and the product color on a shell's site.
 */
export function Mark({ size = 24, stroke = 7.5, label, className, ...props }: MarkProps) {
  return (
    <svg
      viewBox="0 0 64 64"
      width={size}
      height={size}
      className={['xs-mark', className].filter(Boolean).join(' ')}
      role={label ? 'img' : undefined}
      aria-label={label}
      aria-hidden={label ? undefined : true}
      {...props}
    >
      <path d="M12 14 L29 32 L12 50" stroke="var(--xs-ink)" strokeWidth={stroke} />
      <path d="M52 14 L35 32 L52 50" stroke="var(--xs-accent)" strokeWidth={stroke} />
    </svg>
  );
}
