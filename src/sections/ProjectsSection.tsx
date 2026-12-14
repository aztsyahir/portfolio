import { motion, useScroll, useTransform, type MotionValue } from 'framer-motion';
import { useRef } from 'react';
import FadeIn from '../components/FadeIn';
import { PROJECTS, type Project } from '../data/profile';

const RADIUS = 'rounded-[40px] sm:rounded-[50px] md:rounded-[60px]';
const IMG_RADIUS = 'rounded-[24px] sm:rounded-[36px] md:rounded-[48px]';

function ProjectCard({
  project,
  index,
  total,
  progress,
}: {
  project: Project;
  index: number;
  total: number;
  progress: MotionValue<number>;
}) {
  const targetScale = 1 - (total - 1 - index) * 0.03;
  const scale = useTransform(progress, [index / total, 1], [1, targetScale]);

  return (
    <div className="sticky top-24 flex h-[85vh] items-start justify-center md:top-32">
      <motion.article
        className={`relative w-full max-w-7xl origin-top border-2 border-[#D7E2EA] p-4 sm:p-6 md:p-8 ${RADIUS}`}
        style={{ scale, top: `${index * 28}px`, background: '#0C0C0C' }}
      >
        {/* Top row */}
        <div className="mb-4 flex flex-col gap-4 px-2 sm:mb-6 sm:px-4 md:mb-8 lg:flex-row lg:items-center lg:justify-between">
          <div className="flex items-center gap-4 sm:gap-6 md:gap-8">
            <span className="hero-heading font-black leading-none" style={{ fontSize: 'clamp(3rem, 8vw, 120px)' }}>
              {String(index + 1).padStart(2, '0')}
            </span>
            <div className="flex flex-col gap-1">
              <span
                className="font-light uppercase tracking-widest text-[#D7E2EA]/60"
                style={{ fontSize: 'clamp(0.7rem, 1.1vw, 0.95rem)' }}
              >
                {project.category} · {project.period}
              </span>
              <h3 className="font-medium uppercase text-[#D7E2EA]" style={{ fontSize: 'clamp(1.1rem, 2.4vw, 2.2rem)' }}>
                {project.name}
              </h3>
              <p
                className="hidden max-w-2xl font-light leading-snug text-[#D7E2EA]/70 sm:block"
                style={{ fontSize: 'clamp(0.8rem, 1.1vw, 1rem)' }}
              >
                {project.description}
              </p>
            </div>
          </div>
          <ul className="flex flex-wrap gap-2 lg:max-w-[300px] lg:justify-end">
            {project.tags.map((tag) => (
              <li
                key={tag}
                className="whitespace-nowrap rounded-full border border-[#D7E2EA]/40 px-3 py-1 text-xs uppercase tracking-wider text-[#D7E2EA] sm:text-sm"
              >
                {tag}
              </li>
            ))}
          </ul>
        </div>

        {/* Bottom row */}
        <div className="flex gap-3 sm:gap-4">
          <div className="flex w-[40%] flex-col gap-3 sm:gap-4">
            {project.logo ? (
              <div
                className={`flex w-full items-center justify-center p-4 sm:p-6 md:p-8 ${IMG_RADIUS}`}
                style={{ height: 'clamp(110px, 14vw, 210px)', background: project.logo.background }}
              >
                <img
                  src={project.logo.src}
                  alt={`${project.name} logo`}
                  loading="lazy"
                  className="max-h-full w-full object-contain"
                />
              </div>
            ) : (
              <img
                src={project.col1[0]}
                alt={`${project.name} screen 1`}
                loading="lazy"
                className={`w-full object-cover ${IMG_RADIUS}`}
                style={{ height: 'clamp(110px, 14vw, 210px)' }}
              />
            )}
            <img
              src={project.col1[1]}
              alt={`${project.name} screen 2`}
              loading="lazy"
              className={`w-full object-cover ${IMG_RADIUS}`}
              style={{ height: 'clamp(140px, 19vw, 300px)' }}
            />
          </div>
          <div className="w-[60%]">
            <img
              src={project.col2}
              alt={`${project.name} main screen`}
              loading="lazy"
              className={`h-full w-full object-cover ${IMG_RADIUS}`}
            />
          </div>
        </div>
      </motion.article>
    </div>
  );
}

export default function ProjectsSection() {
  const containerRef = useRef<HTMLDivElement>(null);
  const { scrollYProgress } = useScroll({ target: containerRef, offset: ['start start', 'end end'] });

  return (
    <section
      id="projects"
      className="relative z-10 -mt-10 rounded-t-[40px] px-5 pb-20 pt-20 sm:-mt-12 sm:rounded-t-[50px] sm:px-8 sm:pt-24 md:-mt-14 md:rounded-t-[60px] md:px-10 md:pt-32"
      style={{ background: '#0C0C0C' }}
    >
      <FadeIn y={40}>
        <h2
          className="hero-heading mb-16 text-center font-black uppercase leading-none tracking-tight sm:mb-20 md:mb-28"
          style={{ fontSize: 'clamp(3rem, 12vw, 160px)' }}
        >
          Projects
        </h2>
      </FadeIn>

      <div ref={containerRef} className="relative">
        {PROJECTS.map((project, i) => (
          <ProjectCard key={project.name} project={project} index={i} total={PROJECTS.length} progress={scrollYProgress} />
        ))}
      </div>
    </section>
  );
}
