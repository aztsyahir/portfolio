import type { ReactNode } from 'react';

interface OutlineButtonProps {
  href: string;
  children: ReactNode;
  download?: boolean;
  external?: boolean;
}

/** Ghost/outline pill button (the "Live Project" style from the original design). */
export default function OutlineButton({ href, children, download, external }: OutlineButtonProps) {
  return (
    <a
      href={href}
      download={download}
      target={external ? '_blank' : undefined}
      rel={external ? 'noreferrer' : undefined}
      className="inline-flex items-center gap-2 whitespace-nowrap rounded-full border-2 border-[#D7E2EA] px-8 py-3 sm:px-10 sm:py-3.5 text-sm sm:text-base font-medium uppercase tracking-widest text-[#D7E2EA] transition-colors duration-200 hover:bg-[#D7E2EA]/10"
    >
      {children}
    </a>
  );
}
