import { useEffect, useRef, useState } from 'react';

// Original illustrations generated for this portfolio: skill tiles on row 1, project screens on row 2.
const SKILL_TILES = Array.from({ length: 12 }, (_, i) => `/images/skills/skill-${String(i + 1).padStart(2, '0')}.svg`);
const PROJECT_TILES = ['vams', 'fraudx', 'kiosk', 'nav'].flatMap((p) =>
  [1, 2, 3].map((n) => `/images/projects/${p}-${n}.svg`)
);
// Interleave so neighbouring screens come from different projects
const PROJECT_ROW = [0, 1, 2].flatMap((n) => [0, 1, 2, 3].map((p) => PROJECT_TILES[p * 3 + n]));

const ROW_1 = [...SKILL_TILES, ...SKILL_TILES, ...SKILL_TILES];
const ROW_2 = [...PROJECT_ROW, ...PROJECT_ROW, ...PROJECT_ROW];

function Row({ images, transform }: { images: string[]; transform: string }) {
  return (
    // Outer wrapper offsets the tripled strip by one set so neither edge is ever exposed.
    <div className="w-max" style={{ transform: 'translateX(-33.333%)' }}>
      <div className="flex w-max gap-3" style={{ transform, willChange: 'transform' }}>
        {images.map((src, i) => (
        <img
          key={i}
          src={src}
          alt=""
          loading="lazy"
          className="h-[270px] w-[420px] flex-shrink-0 rounded-2xl object-cover"
        />
        ))}
      </div>
    </div>
  );
}

export default function MarqueeSection() {
  const sectionRef = useRef<HTMLElement>(null);
  const [offset, setOffset] = useState(0);

  useEffect(() => {
    let frame = 0;
    const update = () => {
      if (!sectionRef.current) return;
      const sectionTop = sectionRef.current.getBoundingClientRect().top + window.scrollY;
      setOffset((window.scrollY - sectionTop + window.innerHeight) * 0.3);
    };
    const onScroll = () => {
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(update);
    };
    update();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    return () => {
      cancelAnimationFrame(frame);
      window.removeEventListener('scroll', onScroll);
      window.removeEventListener('resize', onScroll);
    };
  }, []);

  return (
    <section
      ref={sectionRef}
      className="flex flex-col gap-3 overflow-hidden pb-10 pt-24 sm:pt-32 md:pt-40"
      style={{ background: '#0C0C0C' }}
    >
      <Row images={ROW_1} transform={`translateX(${offset - 200}px)`} />
      <Row images={ROW_2} transform={`translateX(${-(offset - 200)}px)`} />
    </section>
  );
}
